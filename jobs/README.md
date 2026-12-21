# Job Search Tracker

Tracks target companies, open roles, scoring, and which resume variant maps to each target.

## Files

- [`groups.md`](./groups.md) — The 4 job groupings (`em`, `tlm`, `engineer`, `tpm`) and how each maps to its maintained resume.
- [`scoring.md`](./scoring.md) — Hard filters, weighted 1–5 rubric, decision tiers, and variant mapping.
- [`companies.csv`](./companies.csv) — Target company list with initial scores, best base variant, work mode, and status.
- [`score.py`](./score.py) — Recalculates weighted scores/tiers and prints a ranked or grouped summary.

## Quick Commands

```bash
# View targets grouped by resume track (em, tlm, engineer, tpm)
python3 jobs/score.py --by-group

# View full ranked table or filter by group / tier
python3 jobs/score.py
python3 jobs/score.py --group em
python3 jobs/score.py --tier "Tier 1"

# Rebuild PDFs for all job groups into dist/
python3 generate_pdf.py --all

# Recalculate and sort companies.csv after editing scores or weights
python3 jobs/score.py --write
```

## Status Lifecycle

`researching` -> `watching` -> `tailoring` -> `applied` -> `interviewing` -> `offer` / `passed`

## Turning a Target into a Tailored Resume

1. Pick a Tier 1 target and save the specific job posting details in `notes` (or a `jobs/roles/<company-role>.md` file).
2. Copy the closest base variant (`tlm`, `tpm`, or `engineer`) into `variants/<company-role>/`:
   ```bash
   cp -r variants/tlm variants/aurora-release-tlm
   ```
3. Tailor `summary.tex`, `Employment.tex`, `skills.tex`, and `distinctions.tex` for that role.
4. Build the PDF:
   ```bash
   python3 generate_pdf.py --variant aurora-release-tlm --open
   ```

## Useful Job-Board Search Queries

- `"Release Manager" OR "Release TPM" autonomous vehicles OR robotics`
- `"Engineering Operations" "autonomous" OR "robotics" remote`
- `"Technical Lead Manager" "Release" OR "Developer Productivity" OR "Test Infrastructure"`
- `"Evaluation Infrastructure" OR "Simulation" "Engineering Manager" robotics`
