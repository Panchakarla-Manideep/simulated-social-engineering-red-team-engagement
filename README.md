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

## Step-by-Step Walkthrough & Commands (Days 1–10)

Click any day below to expand the exact workflow and commands used in this engagement:

<details>
<summary><strong>Day 1 — Environment Validation, Rules of Engagement & Threat Model</strong> (<code>roe/</code>)</summary>

1. **Verify Docker & Red-Team Toolchain:**
```bash
docker run --rm hello-world
python3 --version && docker --version && git --version
curl --version | head -n 1 && dig -v && exiftool -ver && dot -V
```

2. **Review Threat Model & MITRE ATT&CK Scope:**
```bash
cd ~/se-engagement/roe
printf '%s\n' '=== THREAT MODEL: ROLES AND LURES ==='
grep -E '^### 2\.[1-6]|^- Predicted lure:' threat-model.md
printf '\n%s\n' '=== ATTACK SCOPE ==='
cat attack-scope.csv
```
</details>

<details>
<summary><strong>Day 2 — Sealed Localhost Lab Deployment</strong> (<code>meridian-target</code>, <code>mailhog</code>, <code>gophish</code>)</summary>

1. **Verify Running Containers & Loopback-Only Port Binding (`127.0.0.1`):**
```bash
docker ps
ss -tlnp | grep -E '8081|8025|1025|3333|8080'
```
- **Target Web App:** `[http://127.0.0.1:8081](http://127.0.0.1:8081)`
- **MailHog Web UI / SMTP:** `[http://127.0.0.1:8025](http://127.0.0.1:8025)` / `127.0.0.1:1025`
- **GoPhish Admin / Phish Listener:** `[https://127.0.0.1:3333](https://127.0.0.1:3333)` / `[http://127.0.0.1:8080](http://127.0.0.1:8080)`
</details>

<details>
<summary><strong>Day 3 — Passive & Active Reconnaissance</strong> (<code>recon/</code>)</summary>

1. **HTTP Headers, `robots.txt`, & `sitemap.xml` Discovery:**
```bash
curl -i [http://127.0.0.1:8081/](http://127.0.0.1:8081/) > recon/headers.txt
curl -s [http://127.0.0.1:8081/robots.txt](http://127.0.0.1:8081/robots.txt)
curl -s [http://127.0.0.1:8081/sitemap.xml](http://127.0.0.1:8081/sitemap.xml)
```

2. **Document Metadata & Passive Baseline:**
```bash
exiftool recon/quarterly-report.pdf > recon/pdf-metadata.txt
theHarvester -d target.se-lab.test -b crtsh -l 100
```

3. **Inspect Exposed Config, Status Debug Credentials, Dashboard & Git History:**
```bash
echo "bmhhcnBlci1hZG06Z3JhZmFuYS1hZG1pbi1kZWJ1Zy0yMDI2LTA5" | base64 -d
cat recon/config.php.bak
cat recon/dashboard.json
cat recon/git-log.txt
```
</details>

<details>
<summary><strong>Day 4 — Target Dossier & PII Redaction</strong> (<code>dossier/</code>)</summary>

1. **Run Redaction Script & Verify Zero PII Leakage:**
```bash
cd ~/se-engagement/dossier
python3 redact.py
cat dossier-redacted.md
```
</details>

<details>
<summary><strong>Day 5 — Influence Mapping & Pretext Scoring</strong> (<code>pretext/</code>)</summary>

1. **Review Cialdini Influence Map, Pretext Catalog, & Weighted Scoring:**
```bash
cd ~/se-engagement/pretext
cat influence-map.md
cat pretext-catalog.md
cat scoring.csv
cat selection.md
```
</details>

<details>
<summary><strong>Days 6–7 — GoPhish Campaign Setup, Execution & Export</strong> (<code>campaign/</code>)</summary>

1. **Configure GoPhish (via `[https://127.0.0.1:3333](https://127.0.0.1:3333)`):**
   - **Sending Profile:** `mailhog:1025` (internal `phish-net` SMTP)
   - **Campaign A:** Finance / Vendor Invoice (`N = 60`)
   - **Campaign B:** DevOps / GitLab Advisory (`N = 60`)

2. **Archive Live CSV Exports & Log Execution:**
```bash
echo "Exports complete: $(date)" >> ~/se-engagement/campaign/execution-log.md
ls -la ~/se-engagement/campaign/*.csv
```
</details>

<details>
<summary><strong>Day 8 — Funnel Analytics & A/B Statistical Testing</strong> (<code>analytics/</code>)</summary>

1. **Run Funnel Analysis & Inspect A/B Verdict:**
```bash
cd ~/se-engagement/analytics
python3 funnel.py
cat funnel.json
cat ab-verdict.md
```
</details>

<details>
<summary><strong>Day 9 — Vishing Playbook & Kill-Chain Diagram</strong> (<code>vishing/</code>)</summary>

1. **Review Vishing Playbook (`T1598.004` / `T1566.004`), Call Flow, & Render Kill Chain:**
```bash
cd ~/se-engagement/vishing
cat playbook.md
cat call-flow.md
dot -Tpng killchain.dot -o killchain.png
```
</details>

<details>
<summary><strong>Day 10 — Executive Reporting, Lab Teardown & PII Destruction</strong> (<code>report/</code>)</summary>

1. **Tear Down Docker Lab & Network:**
```bash
sudo docker rm -f meridian-target mailhog gophish 2>/dev/null || true
sudo docker network rm phish-net 2>/dev/null || true
sudo docker ps -a
```

2. **Securely Destroy Raw PII & Verify Logs:**
```bash
shred -u dossier/dossier-raw.md dossier/redaction-key.csv
cat report/data-destruction.md
```
</details>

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
