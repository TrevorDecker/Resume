# Job Search Tracker

Tracks target companies, open roles, scoring, and which resume variant maps to each target.

## Files

- [`scoring.md`](./scoring.md) — Hard filters, weighted 1–5 rubric, decision tiers, and variant mapping.
- [`companies.csv`](./companies.csv) — Target company list with initial scores, best base variant, work mode, and status.
- [`score.py`](./score.py) — Recalculates weighted scores/tiers and prints a ranked summary.

## Quick Commands

```bash
# View full ranked table
python3 jobs/score.py

# Filter by tier, variant, or category
python3 jobs/score.py --tier "Tier 1"
python3 jobs/score.py --variant tlm
python3 jobs/score.py --category "Robotics"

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
