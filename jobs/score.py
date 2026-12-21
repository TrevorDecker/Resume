#!/usr/bin/env python3
"""Score and display target companies/jobs from jobs/companies.csv.

Usage:
    python3 jobs/score.py
    python3 jobs/score.py --by-group
    python3 jobs/score.py --group em
    python3 jobs/score.py --tier "Tier 1"
    python3 jobs/score.py --category "Big Tech"
    python3 jobs/score.py --write
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

JOBS_DIR = Path(__file__).resolve().parent
DEFAULT_CSV = JOBS_DIR / "companies.csv"

# Weights must sum to 1.0 (matches jobs/scoring.md).
WEIGHTS: dict[str, float] = {
    "comp_upside": 0.35,
    "role_fit": 0.20,
    "competitiveness": 0.15,
    "domain_fit": 0.10,
    "company_trajectory": 0.10,
    "lifestyle_fit": 0.10,
}

GROUP_LABELS: dict[str, str] = {
    "em": "Engineering Manager / Director (variants/em/)",
    "tlm": "Technical Lead Manager (variants/tlm/)",
    "engineer": "Staff+ Infrastructure & AI DevEx Engineer (variants/engineer/)",
    "tpm": "Staff / Principal Release TPM (variants/tpm/)",
}


def compute_score(row: dict[str, str]) -> float:
    total = sum(float(row[col]) * weight for col, weight in WEIGHTS.items())
    return round(total * 20.0, 1)


def compute_tier(score: float) -> str:
    if score >= 85.0:
        return "Tier 1"
    if score >= 70.0:
        return "Tier 2"
    if score >= 55.0:
        return "Tier 3"
    return "Pass"


def load_rows(csv_path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)
    for idx, row in enumerate(rows, start=2):
        if None in row:
            raise SystemExit(
                f"Malformed CSV at {csv_path}:{idx} ({row.get('company', '?')}): "
                f"extra unquoted columns {row[None]!r}"
            )
    return fieldnames, rows


def recalculate(rows: list[dict[str, str]]) -> None:
    for row in rows:
        score = compute_score(row)
        row["weighted_score"] = f"{score:.1f}"
        row["tier"] = compute_tier(score)


def write_rows(csv_path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def print_table(rows: list[dict[str, str]]) -> None:
    ranked = sorted(rows, key=lambda r: (-float(r["weighted_score"]), r["company"]))
    if not ranked:
        print("No matching rows.")
        return

    header = (
        f"{'Score':>5}  {'Tier':<6}  {'Est TC':<12}  {'Group':<8}  "
        f"{'Company':<25}  {'Target Level':<28}  {'Work Mode'}"
    )
    print(header)
    print("-" * len(header))
    for r in ranked:
        print(
            f"{float(r['weighted_score']):5.1f}  "
            f"{r['tier']:<6}  "
            f"{r['est_tc_range']:<12}  "
            f"{r['best_variant']:<8}  "
            f"{r['company']:<25}  "
            f"{r['target_level']:<28}  "
            f"{r['work_mode']}"
        )


def print_by_group(rows: list[dict[str, str]]) -> None:
    groups = list(GROUP_LABELS.keys())
    extra = sorted({r["best_variant"] for r in rows} - set(groups))
    for group in groups + extra:
        group_rows = [r for r in rows if r["best_variant"].lower() == group.lower()]
        if not group_rows:
            continue
        label = GROUP_LABELS.get(group, f"{group} (variants/{group}/)")
        print(f"\n=== {label} [{len(group_rows)} targets] ===")
        print_table(group_rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Score and rank target companies/jobs.")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="Path to companies CSV.")
    parser.add_argument("--tier", help='Filter by tier (e.g. "Tier 1").')
    parser.add_argument(
        "--group",
        "--variant",
        dest="group",
        help="Filter by job group / resume variant (em, tlm, engineer, tpm).",
    )
    parser.add_argument(
        "--by-group",
        action="store_true",
        help="Display targets grouped by resume track (em, tlm, engineer, tpm).",
    )
    parser.add_argument("--category", help="Filter by category substring (case-insensitive).")
    parser.add_argument("--status", help="Filter by status.")
    parser.add_argument(
        "--write",
        action="store_true",
        help="Recalculate weighted_score and tier and write back to the CSV (sorted by score).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    fieldnames, rows = load_rows(args.csv)
    recalculate(rows)

    if args.write:
        rows.sort(key=lambda r: (-float(r["weighted_score"]), r["company"]))
        write_rows(args.csv, fieldnames, rows)
        print(f"Updated {args.csv}\n")

    filtered = rows
    if args.tier:
        filtered = [r for r in filtered if r["tier"].lower() == args.tier.lower()]
    if args.group:
        filtered = [r for r in filtered if r["best_variant"].lower() == args.group.lower()]
    if args.category:
        filtered = [r for r in filtered if args.category.lower() in r["category"].lower()]
    if args.status:
        filtered = [r for r in filtered if r["status"].lower() == args.status.lower()]

    if args.by_group:
        print_by_group(filtered)
    else:
        print_table(filtered)


if __name__ == "__main__":
    main()
