# Job Groupings & Maintained Resumes

Each target job belongs to one of four core **job groupings**, each backed by its own maintained resume variant under `variants/<group>/` and compiled PDF under `dist/Trevor_Decker_Resume_<group>.pdf`.

Build all four group resumes at once:
```bash
python3 generate_pdf.py --all
```

View target companies organized by group:
```bash
python3 jobs/score.py --by-group
```

---

## 1. Engineering Manager / Director (`em`)
- **Resume Source:** [`variants/em/`](../variants/em/)
- **PDF Output:** `dist/Trevor_Decker_Resume_em.pdf`
- **Target Titles ($500k–$1M+):** Senior Engineering Manager (M1/M2), Director of Engineering Operations / Release / Validation, Head of Robotics Infrastructure
- **Best-Fit Targets:** NVIDIA (Sr Mgr DRIVE/Isaac), Meta (M1/M2 Reality Labs & DevInfra), Apple (EM AIML/Robotics Infra), Applied Intuition (Director/Sr EM), Anduril (Director Lattice Release/Sim), Databricks (EM Release/DevProd), Figure AI (Director)
- **Positioning Pillars:**
  - Built & led 7-person Engineering Operations org end-to-end (testing, release, logging, data, triage, calibration, verification).
  - Cross-org alignment and measurable ROI (-25% release labor at Waymo, 10x data-pipeline reliability, 3x pallet moves/hr tiger team).
  - Driving org-wide AI-assisted engineering adoption (LLM Slack bot, agentic triage/auto-fix, agentic release automation).
  - Startup-to-scale growth (Embark 16 -> 200+, mentoring engineers, ANSI B56 certification).

---

## 2. Technical Lead Manager (`tlm`)
- **Resume Source:** [`variants/tlm/`](../variants/tlm/)
- **PDF Output:** `dist/Trevor_Decker_Resume_tlm.pdf`
- **Target Titles ($500k–$1M+):** L6/L7 TLM, Head of Robotics Infra (hands-on), Principal / Senior Staff Lead (player-coach)
- **Best-Fit Targets:** Google / DeepMind / Waymo (L6/L7 TLM), Skild AI (Principal / Head of Infra), Physical Intelligence (Staff/Principal Lead), Tesla (Staff/Sr Mgr Optimus & FSD Validation)
- **Positioning Pillars:**
  - Player-coach who both leads the team and personally architects CI/CD, evaluation infra, release hubs, and agentic systems.
  - Deep robotics & autonomous-systems credibility (Waymo, Thirdwave, Embark, Apple Project Titan, CMU).

---

## 3. Staff+ Infrastructure & AI DevEx Engineer (`engineer`)
- **Resume Source:** [`variants/engineer/`](../variants/engineer/)
- **PDF Output:** `dist/Trevor_Decker_Resume_engineer.pdf`
- **Target Titles ($500k–$1M+):** Staff / Senior Staff / Principal SWE — Developer Productivity, Release Engineering, Build/CI (Bazel), Evaluation & Agentic Infra
- **Best-Fit Targets:** Anthropic (Staff+ DevProd), OpenAI (Staff DevProd / Infra), Netflix (L6/L7 Productivity Eng), Cursor (Staff Agentic Infra), xAI (Staff Infra/Eval), Stripe (Staff DevProd), HRT / Citadel / Jane Street (Lead Build & Release Infra)
- **Positioning Pillars:**
  - High-leverage IC systems builder: evaluation infra (-25% release labor), unified release hub, LLM agentic workflow automation, Bazel/Buildkite/Docker/Kubernetes/Nomad, 10x data-pipeline CI reliability.
  - Safety-critical & robotics systems depth (Vision Map Fusion +600% FOV, auto-calibration -15% downtime, ANSI B56 obstacle detector, Unity LiDAR sim).

---

## 4. Staff / Principal Release TPM (`tpm`)
- **Resume Source:** [`variants/tpm/`](../variants/tpm/)
- **PDF Output:** `dist/Trevor_Decker_Resume_tpm.pdf`
- **Target Titles ($500k–$1M+):** L7 Principal Release TPM, Director of Release Management, Staff Release Manager
- **Best-Fit Targets:** Zoox (L7 Principal Release TPM), Aurora Innovation (Director/Principal Release Management)
- **Positioning Pillars:**
  - Release governance across simulation, structured testing, CI/CD, on-road validation, and multi-OEM vehicle configurations.
  - Risk mitigation, safety-case readiness, cross-functional agreement on release-process changes, and automated release-gate metrics.
