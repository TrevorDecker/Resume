#!/usr/bin/env python3
"""Compile the LaTeX resume into a PDF.

Usage:
    python3 generate_pdf.py
    python3 generate_pdf.py --variant em
    python3 generate_pdf.py --variant tlm
    python3 generate_pdf.py --variant tpm
    python3 generate_pdf.py --variant engineer
    python3 generate_pdf.py --all
    python3 generate_pdf.py --list-variants
    python3 generate_pdf.py --open
    python3 generate_pdf.py --serve
"""

from __future__ import annotations

import argparse
import http.server
import os
import re
import shutil
import socket
import socketserver
import subprocess
import sys
import threading
import urllib.error
import urllib.request
import webbrowser
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
VARIANTS_DIR = REPO_ROOT / "variants"
DIST_DIR = REPO_ROOT / "dist"
DEFAULT_SOURCE = "Trevor_Decker_Resume.tex"
DEFAULT_VARIANT = "tlm"
ACTIVE_VARIANT = REPO_ROOT / ".active_variant"
MACTEX_BIN = Path("/Library/TeX/texbin")
AUX_SUFFIXES = (
    ".aux",
    ".log",
    ".out",
    ".synctex.gz",
    ".fls",
    ".fdb_latexmk",
    ".toc",
)


def list_variants() -> list[str]:
    if not VARIANTS_DIR.is_dir():
        return []
    return sorted(
        entry.name
        for entry in VARIANTS_DIR.iterdir()
        if entry.is_dir() and not entry.name.startswith(".")
    )


def resolve_variant(requested: str | None, *, persist: bool = True) -> tuple[str, Path]:
    available = list_variants()
    if not available:
        sys.exit(f"No variant directories found under {VARIANTS_DIR}")

    if requested:
        name = requested
    elif ACTIVE_VARIANT.exists():
        saved = ACTIVE_VARIANT.read_text().strip()
        name = saved if saved in available else (DEFAULT_VARIANT if DEFAULT_VARIANT in available else available[0])
    else:
        name = DEFAULT_VARIANT if DEFAULT_VARIANT in available else available[0]

    path = VARIANTS_DIR / name
    if not path.is_dir():
        sys.exit(f"Unknown variant {name!r}. Available: {', '.join(available)}")

    if persist:
        ACTIVE_VARIANT.write_text(name + "\n")
    return name, path


def find_engine() -> list[str]:
    """Prefer latexmk (handles extra passes); fall back to pdflatex."""
    extra_path = str(MACTEX_BIN) if MACTEX_BIN.is_dir() else None
    search_path = None
    if extra_path:
        search_path = extra_path + os.pathsep + os.environ.get("PATH", "")

    latexmk = shutil.which("latexmk", path=search_path)
    if latexmk:
        return [latexmk, "-pdf", "-interaction=nonstopmode", "-halt-on-error"]

    pdflatex = shutil.which("pdflatex", path=search_path)
    if pdflatex:
        return [pdflatex, "-interaction=nonstopmode", "-halt-on-error"]

    sys.exit(
        "Could not find latexmk or pdflatex. Install MacTeX from "
        "https://tug.org/mactex/mactex-download.html"
    )


def clean_aux_files(source: Path) -> None:
    stem = source.with_suffix("")
    for suffix in AUX_SUFFIXES:
        aux = Path(str(stem) + suffix)
        if aux.exists():
            aux.unlink()


def count_pdf_pages(pdf: Path) -> int | None:
    if shutil.which("pdfinfo"):
        res = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True)
        if res.returncode == 0:
            match = re.search(r"^Pages:\s+(\d+)", res.stdout, re.MULTILINE)
            if match:
                return int(match.group(1))
    if shutil.which("mdls"):
        res = subprocess.run(
            ["mdls", "-raw", "-name", "kMDItemNumberOfPages", str(pdf)],
            capture_output=True,
            text=True,
        )
        if res.returncode == 0 and res.stdout.strip().isdigit():
            return int(res.stdout.strip())
    data = pdf.read_bytes()
    counts = [int(m) for m in re.findall(rb"/Count\s+(\d+)", data)]
    return max(counts) if counts else None


def pdf_http_url(pdf: Path, port: int) -> str:
    return f"http://127.0.0.1:{port}/{pdf.name}"


def is_serving_pdf(pdf: Path, port: int) -> bool:
    try:
        with urllib.request.urlopen(pdf_http_url(pdf, port), timeout=0.5) as response:
            return 200 <= response.status < 300
    except (urllib.error.URLError, TimeoutError, ConnectionError, OSError):
        return False


def find_free_port(start: int) -> int:
    for candidate in range(start, start + 20):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind(("127.0.0.1", candidate))
            except OSError:
                continue
            return candidate
    sys.exit(f"Could not find a free port in {start}-{start + 19}.")


def serve_pdf(pdf: Path, port: int) -> tuple[str, bool]:
    """Serve the PDF over localhost. Returns (url, started_new_server)."""
    if is_serving_pdf(pdf, port):
        return pdf_http_url(pdf, port), False

    directory = pdf.parent

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(directory), **kwargs)

        def log_message(self, format, *args):
            return

    class ReuseTCPServer(socketserver.TCPServer):
        allow_reuse_address = True

    chosen_port = port
    try:
        httpd = ReuseTCPServer(("127.0.0.1", chosen_port), Handler)
    except OSError:
        chosen_port = find_free_port(port + 1)
        httpd = ReuseTCPServer(("127.0.0.1", chosen_port), Handler)

    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return pdf_http_url(pdf, chosen_port), True


def generate_pdf(
    source: Path,
    open_pdf: bool,
    keep_aux: bool,
    serve: bool,
    port: int,
    variant: str | None,
    output: Path | None = None,
    *,
    persist_active: bool = True,
) -> Path:
    if not source.exists():
        sys.exit(f"Source file not found: {source}")

    variant_name, variant_path = resolve_variant(variant, persist=persist_active)
    engine = find_engine()
    command = engine + [source.name]
    uses_latexmk = "latexmk" in engine[0]
    passes = 1 if uses_latexmk else 2  # two pdflatex passes for page refs

    env = os.environ.copy()
    existing_texinputs = env.get("TEXINPUTS", "")
    # Search variant dir first, then repo root, then default TeX paths (trailing sep).
    env["TEXINPUTS"] = f"{variant_path}{os.pathsep}{REPO_ROOT}{os.pathsep}{existing_texinputs}"

    print(f"Compiling {source.name} (variant: {variant_name}) with {Path(engine[0]).name}...")
    for pass_number in range(1, passes + 1):
        if passes > 1:
            print(f"  pass {pass_number}/{passes}")
        result = subprocess.run(
            command,
            cwd=source.parent,
            env=env,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            print(result.stdout)
            print(result.stderr, file=sys.stderr)
            sys.exit(f"LaTeX compilation failed (exit {result.returncode}).")

    pdf = source.with_suffix(".pdf")
    if not pdf.exists():
        sys.exit(f"Compilation finished but PDF was not created: {pdf}")

    if not keep_aux:
        clean_aux_files(source)

    target_pdf = pdf
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(pdf, output)
        target_pdf = output
    else:
        # Keep the checked-in per-variant PDF under dist/ in sync automatically.
        dist_pdf = DIST_DIR / f"{source.stem}_{variant_name}.pdf"
        dist_pdf.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(pdf, dist_pdf)

    pages = count_pdf_pages(target_pdf)
    if pages is not None:
        page_note = f" ({pages} pages)" + (" [WARNING: >2 pages!]" if pages > 2 else "")
    else:
        page_note = ""
    print(f"Wrote {target_pdf}{page_note}")

    url = target_pdf.resolve().as_uri()
    if serve:
        url, started_server = serve_pdf(target_pdf, port)
        print(f"View in browser: {url}")
        webbrowser.open(url)
        if not started_server:
            print("Using the server already running on that port.")
            return target_pdf
        print("Press Ctrl+C to stop the local server.")
        try:
            threading.Event().wait()
        except KeyboardInterrupt:
            print("\nStopped.")
    elif open_pdf:
        webbrowser.open(url)

    return target_pdf


def build_all_variants(source: Path, keep_aux: bool) -> list[Path]:
    variants = list_variants()
    if not variants:
        sys.exit(f"No variant directories found under {VARIANTS_DIR}")

    active = ACTIVE_VARIANT.read_text().strip() if ACTIVE_VARIANT.exists() else DEFAULT_VARIANT
    outputs: list[Path] = []
    for name in variants:
        out_path = DIST_DIR / f"{source.stem}_{name}.pdf"
        outputs.append(
            generate_pdf(
                source=source,
                open_pdf=False,
                keep_aux=keep_aux,
                serve=False,
                port=8765,
                variant=name,
                output=out_path,
                persist_active=False,
            )
        )

    # Leave the root PDF matching the active variant.
    if active in variants:
        generate_pdf(
            source=source,
            open_pdf=False,
            keep_aux=keep_aux,
            serve=False,
            port=8765,
            variant=active,
            persist_active=False,
        )
    return outputs


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a PDF of the resume.")
    parser.add_argument(
        "--source",
        default=DEFAULT_SOURCE,
        help=f"LaTeX source file (default: {DEFAULT_SOURCE})",
    )
    parser.add_argument(
        "--open",
        action="store_true",
        help="Open the PDF in your default browser after it is generated.",
    )
    parser.add_argument(
        "--serve",
        action="store_true",
        help="Serve the PDF at an http://localhost URL and open it in a browser.",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8765,
        help="Port for --serve (default: 8765).",
    )
    parser.add_argument(
        "--keep-aux",
        action="store_true",
        help="Keep LaTeX auxiliary files (.aux, .log, .out, ...).",
    )
    parser.add_argument(
        "--variant",
        help="Variant folder under variants/ to compile (defaults to last used).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Optional path to copy the compiled PDF to (e.g. dist/Trevor_Decker_Resume_em.pdf).",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Compile every variant under variants/ into dist/Trevor_Decker_Resume_<variant>.pdf.",
    )
    parser.add_argument(
        "--list-variants",
        action="store_true",
        help="List available resume variants and exit.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.list_variants:
        for name in list_variants():
            print(name)
        return

    source = Path(args.source)
    if not source.is_absolute():
        source = REPO_ROOT / source

    if args.all:
        build_all_variants(source=source, keep_aux=args.keep_aux)
        return

    generate_pdf(
        source=source,
        open_pdf=args.open,
        keep_aux=args.keep_aux,
        serve=args.serve,
        port=args.port,
        variant=args.variant,
        output=args.output,
    )


if __name__ == "__main__":
    main()
