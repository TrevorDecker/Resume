# Job Scoring Methodology ($500k–$1M+ Target)

A structured rubric for evaluating target companies and specific job openings optimized for **$500k+ floor and $750k–$1M+ target total compensation**.

## 1. Hard Filters (Pass / Fail)

Check these first. If a role fails a hard filter, mark it `passed` without spending time scoring it.

- **Compensation Floor:** Credible path to **$500k+ TC** on day one (base + bonus + liquid equity or high-liquidity tender-offer equity), with upside toward **$750k–$1M+**.
- **Level & Scope:** Must be scoped at **L6/L7 (Staff / Senior Staff / Principal IC)**, **Senior EM / TLM (M2 / L6–L7)**, **Director / Head of Release / EngOps**, or **Principal / Director TPM**. Standard L5 / Senior roles rarely clear $500k.
- **Liquidity & Viability:** Public stock, all-cash comp, or top-tier private company with strong valuation trajectory and regular tender offers (avoid illiquid early paper unless base + upside is exceptional).
- **Work Arrangement:** Acceptable location / remote flexibility (note: many $750k–$1M roles require hybrid in Bay Area, Seattle, NYC, or Pittsburgh — weigh against `lifestyle_fit`).

---

## 2. Weighted Scoring Rubric (1–5 Scale)

Score each dimension from **1 (poor)** to **5 (exceptional)**. The weighted sum is normalized to a **0–100** score:

$$\text{Score} = \sum (\text{rating}_i \times \text{weight}_i) \times 20$$

| Dimension | Weight | What "5" Looks Like | What "3" Looks Like | What "1" Looks Like |
|---|---:|---|---|---|
| **Comp & Upside** (`comp_upside`) | **35%** | **$800k–$1M+ TC** (liquid stock, all-cash, or top AI lab with tenders) | **$500k–$600k TC** (meets floor, modest upside) | **< $400k TC** (fails target; should usually be filtered out) |
| **Role & Scope Fit** (`role_fit`) | **20%** | Direct match to Release/EngOps leadership, CI/CD & eval infra, or agentic developer productivity at Staff+/Director scope | Adjacent scope or narrower authority | Misaligned role or low technical leverage |
| **Competitiveness / Unfair Advantage** (`competitiveness`) | **15%** | Waymo + Thirdwave + Embark + Apple + CMU pedigree is an immediate top-decile signal for this seat | Strong fit, competing against broader generalist pool | Significant domain pivot required |
| **Domain & Tech Excitement** (`domain_fit`) | **10%** | Frontier AI labs, robotics/physical AI, autonomous systems, or high-scale agentic dev-tooling | Solid platform/infra domain outside robotics/AI | Uninspiring domain or legacy stack |
| **Company Trajectory & Liquidity** (`company_trajectory`) | **10%** | Liquid public stock / all-cash or hyper-growth leader with proven tenders and durable moat | Solid company with moderate growth or slower liquidity | High risk, flat stock, or illiquid paper |
| **Work Arrangement & Lifestyle** (`lifestyle_fit`) | **10%** | Remote-first or ideal city hybrid, sustainable pace | Hybrid in major hub or moderate on-call/travel | Strict 5-day onsite in undesired location + burnout culture |

---

## 3. Decision Tiers

| Weighted Score | Tier | Action |
|---:|---|---|
| **85 – 100** | **Tier 1 (Priority)** | Create a dedicated `variants/<company-role>/` resume, pursue a warm referral, target L6/L7/Director calibration. |
| **70 – 84** | **Tier 2 (Strong)** | Tailor the closest base variant (`tlm`, `engineer`, or `tpm`) and apply selectively. |
| **55 – 69** | **Tier 3 (Watchlist)** | Only pursue if a Director/Principal-level seat opens that clears the $500k+ floor. |
| **< 55** | **Pass** | Skip. |

---

## 4. Track Strategy for Reaching $500k–$1M+

- **`tlm` / `engineer` (Highest Comp Ceiling):** Staff / Senior Staff / Principal SWE, TLM, or Senior EM (L6/L7, E6/E7, M2) in **AI Labs, Big Tech Infra/Robotics, and Quant DevInfra** is the cleanest path to $600k–$1M+.
- **`tpm` (Selective High Ceiling):** TPM comp generally trails SWE/EM at the same level, so only target **L7 / Principal / Director Release TPM** seats at Big Tech (Meta, Google/Waymo, Amazon/Zoox, NVIDIA) or frontier labs where TC still clears $500k–$800k+.
- **Positioning Lever:** Emphasize your rare intersection of **safety-critical release/eval infrastructure (Waymo/Thirdwave/Embark/Apple)** + **LLM/agentic workflow automation** — that AI-automation multiplier is what unlocks Staff+/Senior EM leveling in 2026.

---

## 5. Customizing Weights

Weights live in [`score.py`](./score.py) (`WEIGHTS` dict). Edit them and run:

```bash
python3 jobs/score.py --write
```
