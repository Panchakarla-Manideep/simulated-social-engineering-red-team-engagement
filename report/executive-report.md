# Meridian Outfitters — Executive Engagement Report

## 1. Executive Summary
An authorized 10-day simulated social engineering assessment was conducted against the Meridian Outfitters laboratory environment (`127.0.0.1:8081`) to evaluate both technical information exposure and employee phishing susceptibility. The top finding was an exposed backup configuration file (`/config.php.bak`) containing plaintext PostgreSQL database credentials and weak SHA-1 administrator password hashes, alongside an exposed `.git` repository (`/deploy/.git`) and hardcoded debug credentials in `status.html`. In simulated phishing tests across a 60-target-per-lure modeled cohort, the Finance vendor-invoice lure saw a 15.0% credential submission rate versus 10.0% for the GitLab CI lure, though statistical testing ($z = 0.83$) showed no significant winner at this sample size. Addressing the exposed server artifacts immediately and deploying phishing-resistant MFA will substantially reduce Meridian Outfitters' external attack surface.

## 2. Scope and Authorization
This engagement was executed strictly under the signed Day 1 Rules of Engagement (`roe/rules-of-engagement.md`, signed by Lead Operator **P.V.S Manideep** and Approver **Mahesh Sir**):
- **Clause 1 (Authorization):** Authorized in an instructional capacity against a fabricated laboratory target (`Meridian Outfitters`).
- **Clause 2 (In-Scope Assets):** Strictly `127.0.0.1:8081` (Meridian target), `127.0.0.1:3333/8080` (GoPhish), and `127.0.0.1:1025/8025` (MailHog).
- **Clause 3 (Out-of-Scope):** Any real domain, mailbox, person, or external service; `@target.se-lab.test` is fabricated and non-routable.
- **Clause 4 (Behavior):** No real credentials, no real PII transmitted; only obviously fabricated test values (`labuser` / `NotARealPassword!`).
- **Clause 5 (Safeword):** `HALT-MERIDIAN` halts all activity immediately.
- **Clause 6 (Cease-Fire):** `docker compose down -v` / container removal terminates the lab.
- **Clause 7 & 8 (Data Handling & Retention):** Raw dossiers remain private and are destroyed via `shred -u` on Day 10.

## 3. Methodology
- **Days 1–2 (Bootstrap & Sealed Lab):** Provisioned the workstation toolchain (`git`, `curl`, `dig`, `exiftool`, `theHarvester`, `graphviz`, Python `.venv`), authored the RoE and pre-recon threat model, and stood up the loopback-isolated lab (`meridian-target`, `mailhog`, `gophish`).
- **Days 3–4 (OSINT & PII Redaction):** Performed HTTP header fingerprinting, `robots.txt`/`sitemap.xml` enumeration, PDF metadata extraction, exposed file inspection, and automated staff scraping (`recon.py`), then tokenized all real identifiers in `dossier-raw.md` into `dossier-redacted.md` (`redact.py`) verified leak-free.
- **Days 5–7 (Pretexting & Campaign Execution):** Mapped all five personas to Cialdini influence principles, drafted and scored four pretexts, built `Campaign-A` and `Campaign-B` assets in GoPhish with mandatory `LAB SIMULATION` banners, and executed the campaigns per `behavior-plan.csv`.
- **Days 8–9 (Analytics, Vishing & Kill Chain):** Analyzed the modeled cohort (`N = 60` per lure) via `funnel.py`, authored an honest two-proportion z-test verdict (`ab-verdict.md`), designed a non-credential vishing playbook (`vishing/playbook.md`) and 4-branch call flow (`vishing/call-flow.md`), and rendered the MITRE ATT&CK kill chain (`vishing/killchain.png`).

## 4. Findings
1. **Exposed PHP Configuration Backup (`/config.php.bak`) — Critical:** Recovered directly via `robots.txt` Disallow listing. Evidence: `'password' => 'M3rid1@n-Portal-2024!'` (`db-internal.target.se-lab.test`) and legacy SHA-1 hashes for `nharper-adm` and `svc-ci`.
2. **Exposed Git Repository (`/deploy/.git`) — Critical:** Directory listing enabled on `/deploy/`. Evidence: `git-config.txt` reveals `url = git@gitlab.target.se-lab.test:web/meridian-portal.git` and `git-log.txt` leaks 6 commits and 4 developer email addresses (`kwame.osei@`, `maria.silva@`, `nharper@`, `svc-ci@`).
3. **Hardcoded Base64 Debug Credential & Internal Host Map (`/status.html`) — High:** Evidence: HTML comment `<!-- debug-token(base64): bmhhcnBlci1hZG06Z3JhZmFuYS1hZG1pbi1kZWJ1Zy0yMDI2LTA5 -->` decodes to `nharper-adm:grafana-admin-debug-2026-09`, alongside 7 internal hostnames (`gitlab.`, `grafana.`, `vpn.`, `wiki.`, etc.).
4. **Unauthenticated Monitoring Telemetry (`/monitoring/dashboard.json`) — High:** Evidence: Exposes 5 `recent_logins` with internal source IPs and 4 `network_segments` (`10.11.4.0/24` admin-lan, `10.11.6.0/24` corporate-lan, `10.11.9.0/24` ci-lan, `10.11.12.0/24` dmz).
5. **Sensitive Metadata in Public PDFs (`/assets/quarterly-report.pdf`, `/careers/*.pdf`) — Medium:** Evidence: `exiftool` extracted internal username `nharper-adm` (`Meridian Payroll Export v3.2`) and staff names `Lena Fisher` and `Nadia Harper`.
6. **Verbose Server Headers & EOL PHP (`/`) — Medium:** Evidence: `curl -I` returned `X-Powered-By: PHP/7.4.29`, `X-App: Meridian-Portal/2.3.1`, `X-Backend: okta-sso; m365; postgres-14`, `X-Build-Pipeline: gitlab-runner #4287`, and `X-Content-Author: svc-ci@gitlab.target.se-lab.test`.
7. **Homepage Developer Comments & CMS Metadata (`/`) — Low:** Evidence: `<meta name="generator" content="Meridian-CMS 4.2.1">` and `<!-- TODO(dev): portal login moved to portal.target.se-lab.test, remove old /portal-admin/ path -->`.

## 5. Analytics
[../analysis/funnel.png]

- **Lure A (Finance / Vendor Invoice):** 60 targets → 51 opened (**85.0%**) → 25 clicked (**41.7%**) → 9 submitted (**15.0%**).
- **Lure B (GitLab CI):** 60 targets → 40 opened (**66.7%**) → 18 clicked (**30.0%**) → 6 submitted (**10.0%**).
- **A/B Verdict:** A two-proportion z-test yielded **$z = 0.83$** ($|z| < 1.96$), meaning the 5.0 percentage-point gap is **not statistically significant** at the 5% level. Approximately **686 targets per lure** would be required for 80% statistical power. Neither lure is declared a winner; defensive controls must cover both Finance and Engineering workflows.

## 6. Remediation
See `report/remediation.md` for the full finding-to-control matrix pairing every Section 4 finding with a concrete engineering or operational control and priority (`P0`, `P1`, `P2`).

## 7. ATT&CK Appendix
[../vishing/killchain.png]

- **Recon (`T1592.002`, `T1589.002`):** HTTP headers, `robots.txt`, `sitemap.xml`, PDF metadata, and `.git` commit logs provided the stack, org chart, and internal handles (`kosei`, `nharper-adm`).
- **Creds & Org Map (`T1552.001`, `T1591.002`):** `config.php.bak` and `dashboard.json` revealed unsecured credentials and internal network segments.
- **Resource Dev (`T1583`):** Sealed GoPhish + MailHog infrastructure staged on `127.0.0.1`.
- **Initial Access (`T1566.002`):** Spearphishing links delivered via `Campaign-A` and `Campaign-B` to capture credentials on simulated landing pages.
- **Vishing Follow-Up (`T1598.004`):** Design-only voice pretext targeting `kosei` / `gitlab-runner #4287` with narrow non-credential verification and `HALT-MERIDIAN` abort control.
- **Objective (`T1078`):** Valid account and release-process access demonstrated end-to-end.
