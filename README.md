# Meridian Outfitters — Simulated Social Engineering Red-Team Engagement

**Operator:** P.V.S Manideep  
**Approver:** Mahesh Sir  
**Environment:** Isolated Localhost Lab (`127.0.0.1`) | **Status:** Completed & Decommissioned (`2026-12-15`)

> **Ethics & Safety Notice:** This 10-day engagement was conducted strictly inside an authorized, loopback-sealed Docker environment (`127.0.0.1`) using fabricated personas and synthetic data (`@target.se-lab.test`). No real employees were contacted, and all synthetic PII artifacts were destroyed via `shred -u` upon completion.

---

## Key Deliverables

| Deliverable | Description | Link |
| :--- | :--- | :--- |
| **Final Submission PDF** | Complete 39-page documented walkthrough with 40 verified screenshots | [View PDF](report/Meridian-Final-Project-Student-Template.pdf) |
| **Executive Report** | Full engagement narrative, attack paths, and business impact | [executive-report.md](report/executive-report.md) |
| **Remediation Matrix** | Prioritized P0 / P1 / P2 technical and human-layer controls | [remediation.md](report/remediation.md) |
| **Vishing Playbook** | Day 9 voice-phishing pretext (`T1598.004` / `T1566.004`) & call tree | [vishing/playbook.md](vishing/playbook.md) |
| **Data Destruction Log** | Verification of lab teardown and `shred -u` PII sanitization | [data-destruction.md](report/data-destruction.md) |

---

## Campaign Analytics Summary (Day 8)

Two simulated phishing lures (`N = 60` targets each) were evaluated via GoPhish and MailHog:

| Campaign | Targets | Opened | Clicked | Submitted | Susceptibility Gap |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **A — Finance / Vendor Invoice** | 60 | 51 (85.0%) | 25 (41.7%) | 9 (15.0%) | 26.7% |
| **B — DevOps / GitLab Advisory** | 60 | 40 (66.7%) | 18 (30.0%) | 6 (10.0%) | 20.0% |

- **Statistical Verdict:** `z = 0.83` (not statistically significant at α = 0.05; ~686 targets per lure needed for 80% power).

---

## Vishing Kill Chain (Day 9)

[vishing/killchain.png]

---

## Engagement Phases (Days 1–10)

- **Days 1–2 (`roe/`):** Toolchain validation, signed Rules of Engagement, and sealed Docker lab (`meridian-target`, `mailhog`, `gophish`).
- **Days 3–4 (`recon/`, `dossier/`):** Header/sitemap/metadata recon, Base64 & legacy hash discovery, and PII redaction (`redact.py`).
- **Days 5–7 (`pretext/`, `campaign/`):** Cialdini influence mapping, pretext scoring, GoPhish campaign setup, and simulated execution.
- **Days 8–10 (`analytics/`, `vishing/`, `report/`):** Funnel analysis, vishing kill-chain design, executive reporting, and full lab teardown.
