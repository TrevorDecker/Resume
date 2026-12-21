Resume
======

My Resume

A webpage about me can be found at https://trevordecker.github.io/Resume/

Setup LaTeX:
    https://tug.org/mactex/mactex-download.html

Generate a PDF:
    python3 generate_pdf.py
    python3 generate_pdf.py --serve

Build a specific variant (remembers your last choice in `.active_variant`):
    python3 generate_pdf.py --variant em
    python3 generate_pdf.py --variant tlm
    python3 generate_pdf.py --variant tpm
    python3 generate_pdf.py --variant engineer
    python3 generate_pdf.py --all
    python3 generate_pdf.py --list-variants

    em         engineering manager / director: org leadership, release strategy, AI enablement
    tlm        tech lead manager: leads the team and still builds the tooling
    tpm        technical program manager: release programs, gates, cross-team alignment
    engineer   individual contributor: CI, test infrastructure, release & agentic tooling

Structure:
    Shared sections (repo root):
        preamble.tex              packages, header, footer, macros
        Education.tex             school, internships, TA / research
        activities.tex            activities
        Trevor_Decker_Resume.tex  document order only

    Variant-specific sections (`variants/<name>/`):
        summary.tex               summary
        Employment.tex            jobs
        distinctions.tex          patents, awards
        skills.tex                skills

To add a new tailored variant (e.g. for a specific role), create a new folder
under `variants/<name>/` with the sections you want to customize and run
`python3 generate_pdf.py --variant <name>`.

Unused options are kept as comments at the bottom of each section file,
under `% --- unused / optional ---`.
