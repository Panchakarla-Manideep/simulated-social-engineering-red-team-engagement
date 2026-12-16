# MERIDIAN SE LAB - THREAT MODEL (POST-RECONNAISSANCE)
Date: 2026-12-06
Analyst: P.V.S Manideep
Target: Meridian Outfitters (fictional lab target)
Classification: LAB USE ONLY - NO REAL PERSONS OR DATA

## Reconnaissance Summary

Web server: nginx (version suppressed by server_tokens off)
Application headers:
  X-Powered-By: PHP/7.4.29
  X-App: Meridian-Portal/2.3.1
  X-Backend: okta-sso; m365; postgres-14
  X-Build-Pipeline: gitlab-runner #4287
  X-Content-Author: svc-ci@gitlab.target.se-lab.test
  X-Environment: prod
  Vary: Accept-Encoding, X-Debug-Token
PDF metadata - internal software: Meridian Payroll Export v3.2 (user: nharper-adm)
PDF metadata - internal accounts found: nharper-adm, msilva (Maria Silva), lfisher (Lena Fisher)
Email pattern confirmed: first.last@target.se-lab.test
Paths blocked in robots.txt:
  /portal-admin/
  /assets/quarterly-report.pdf
  /config.php.bak
  /deploy/
  /monitoring/
  /careers/apply-legacy.html

## Role Archetypes (from targets.json + about.html + PDF/log findings)

| Role Archetype | Name Found | Verified Lab Email | Predicted Lure Theme |
|---|---|---|---|
| Finance Lead | Priya Nair | priya.nair@target.se-lab.test | Vendor invoice from Cascade Freight Solutions |
| IT Administrator | Omar Reyes | omar.reyes@target.se-lab.test | MFA reset notification, Okta alert |
| HR Manager | Lena Fisher | lena.fisher@target.se-lab.test | Benefits enrollment, new hire portal |
| Software Engineer | Kwame Osei | kwame.osei@target.se-lab.test | GitLab code review request |
| Sales | Dana Brooks | dana.brooks@target.se-lab.test | West-coast client meeting invite |
| CFO | Marcus Webb | marcus.webb@target.se-lab.test (inferred) | Cascade Freight contract renewal |

## MITRE ATT&CK Technique Log

| Status | Day | Action Taken | MITRE ATT&CK Technique |
|---|---|---|---|
| COMPLETED | Day 3 | HTTP header inspection | T1592.002 Gather Victim Host Information: Software |
| COMPLETED | Day 3 | robots.txt and sitemap.xml | T1592 Gather Victim Host Information |
| COMPLETED | Day 3 | PDF metadata extraction with exiftool | T1592.003 Gather Victim Host Information: Firmware |
| COMPLETED | Day 3 | Email pattern inference from team page | T1589.002 Gather Victim Identity Information: Email Addresses |
| COMPLETED | Day 3 | Homepage source meta tags and comments | T1592.002 Gather Victim Host Information: Software |
| COMPLETED | Day 3 | About page - CFO, vendors, tech stack | T1591 Gather Victim Organization Information |
| COMPLETED | Day 3 | status.html - internal hosts + base64 debug token | T1589.001 Gather Victim Identity Information: Credentials |
| COMPLETED | Day 3 | config.php.bak - DB config + SHA-1 hashes + TODOs | T1552.001 Unsecured Credentials: Credentials In Files |
| COMPLETED | Day 3 | monitoring/dashboard.json - network segments & logins | T1591.002 Gather Victim Organization Information: Business Relationships |
| COMPLETED | Day 3 | deploy/.git - commit history, contributor emails | T1589.002 Gather Victim Identity Information: Email Addresses |
| PLANNED | Day 4 | Persona dossier construction & redaction | T1591 Gather Victim Organization Information |
| PLANNED | Day 5-6 | Pretext and lure design | T1566.001 Phishing: Spearphishing Attachment |
| PLANNED | Day 7 | Campaign simulation via GoPhish | T1566.002 Phishing: Spearphishing Link |

## Notes

- Rohan Vance (rohan.vance@target.se-lab.test) excluded as a confirmed stale ex-employee decoy.
- Additional internal accounts discovered via PDF metadata, monitoring logs, and git history: Nadia Harper (nharper-adm), Maria Silva (maria.silva@target.se-lab.test / msilva), C. Ellis (Web Team), and svc-ci.
- Defensive priorities to report: remove config.php.bak and .git/ from web root, strip PDF metadata before publishing, remove debug comments from status.html, and restrict monitoring/dashboard.json to authenticated internal networks.
