# Meridian Outfitters — Simulated Social Engineering Red-Team Engagement

**Author / Lead Operator:** P.V.S Manideep  
**Approver:** Mahesh Sir  
**Environment:** Isolated Localhost Lab (`127.0.0.1`) | **Status:** Completed & Decommissioned (`2026-12-15`)

> **Disclaimer & Ethics Notice:** This 10-day red-team simulation was conducted strictly inside an authorized, loopback-sealed Docker lab (`127.0.0.1`) using fabricated personas (`@target.se-lab.test`). Raw OSINT/target evidence folders are intentionally excluded from this public repository; only the final report and methodology walkthrough are published here.

---

## Final Deliverables

| Deliverable | Description | Link |
| :--- | :--- | :--- |
| **Final Submission PDF** | Complete 39-page documented report with 40 verified screenshots | [View PDF](report/Meridian-Final-Project-Student-Template.pdf) |
| **Executive Report** | Full engagement narrative, attack paths, and business impact | [executive-report.md](report/executive-report.md) |
| **Remediation Matrix** | Prioritized P0 / P1 / P2 technical and human-layer controls | [remediation.md](report/remediation.md) |
| **Data Destruction Log** | Verification of lab teardown and `shred -u` PII sanitization | [data-destruction.md](report/data-destruction.md) |
| **Vishing Kill Chain** | Day 9 voice-phishing attack flow diagram (`T1598.004` / `T1566.004`) | [killchain.png](vishing/killchain.png) |

---

## Prerequisites & One-Line Tool Installation (Ubuntu / WSL2)

Before starting Day 1, install the required lab and OSINT tools:

### 1. Core CLI & OSINT Tools (One-Line Install)
```bash
sudo apt update && sudo apt install -y git curl dnsutils libimage-exiftool-perl graphviz python3 python3-venv python3-pip jq
```
- `git`: Clone repositories and inspect exposed `.git` history.
- `curl`: Fetch raw HTTP headers, `robots.txt`, `sitemap.xml`, and page source.
- `dnsutils` (`dig`): Query DNS records for target domain reconnaissance.
- `libimage-exiftool-perl` (`exiftool`): Extract hidden author/software metadata from PDFs.
- `graphviz` (`dot`): Render the Day 9 kill-chain `.dot` graph into a PNG image.
- `python3` / `python3-venv`: Run PII redaction and statistical funnel scripts in an isolated environment.
- `jq`: Pretty-print and inspect JSON files (e.g., `targets.json`, `dashboard.json`).

### 2. Docker Engine & Docker Compose Installation
```bash
# Official convenience install script for Docker Engine + Compose plugin
curl -fsSL https://get.docker.com | sudo sh

# Allow running Docker without sudo (re-login or run 'newgrp docker' after)
sudo usermod -aG docker $USER

# Verify Docker Engine and Compose v2 installation
docker --version && docker compose version && docker run --rm hello-world
```
- `get.docker.com`: Installs Docker Engine and the `docker compose` plugin so the target app, MailHog, and GoPhish run as isolated containers.
- `usermod -aG docker $USER`: Grants your Linux user permission to manage Docker containers.
- `hello-world`: Confirms Docker daemon can pull and run containers cleanly.

### 3. Project Directory & Python Virtual Environment
```bash
mkdir -p ~/se-engagement/{roe,recon,dossier,pretext,campaign,analytics,vishing,report}
cd ~/se-engagement
python3 -m venv .venv
source .venv/bin/activate
pip install pandas matplotlib scipy theHarvester
```
- `mkdir -p`: Creates the complete phase-by-phase workspace directory tree.
- `python3 -m venv .venv`: Isolates Python packages so they do not conflict with Ubuntu's system Python.
- `pandas` / `matplotlib` / `scipy`: Used on Day 8 for funnel metrics, charts, and the A/B two-proportion z-test.
- `theHarvester`: Performs passive OSINT baseline checks.

---

## Step-by-Step Engagement Walkthrough (Days 1–10)

Click any day below to view the exact commands and what each command does.

<details>
<summary><strong>Day 1 — Toolchain Verification, Rules of Engagement & Threat Model</strong></summary>

```bash
# 1. Confirm all required CLI tools are installed and log versions for audit
python3 --version && docker --version && docker compose version
git --version && curl --version | head -n 1 && dig -v
exiftool -ver && dot -V && theHarvester --version

# 2. Inspect Rules of Engagement scope and threat-model lure hypotheses
cd ~/se-engagement/roe
grep -E '^### 2\.[1-6]|^- Predicted lure:' threat-model.md
cat attack-scope.csv
```
- **Purpose:** Establishes written authorization (RoE), loopback-only safety boundaries (`127.0.0.1`), the emergency safeword (`HALT-MERIDIAN`), and MITRE ATT&CK scope (`T1592`, `T1595`, `T1583`, `T1566.002`, `T1598.004`) before touching any target.
</details>

<details>
<summary><strong>Day 2 — Sealed Localhost Lab Deployment</strong></summary>

```bash
# 1. Create an isolated internal Docker bridge network
sudo docker network create phish-net

# 2. Verify all lab containers are running and bound ONLY to 127.0.0.1
sudo docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
ss -tlnp | grep -E '8081|8025|1025|3333|8080'
```
- `docker network create phish-net`: Links `meridian-target`, `mailhog`, and `gophish` over a private virtual network so GoPhish reaches MailHog at `mailhog:1025` without exposing traffic externally.
- `ss -tlnp`: Confirms every port is bound to `127.0.0.1` (localhost only) instead of `0.0.0.0` (LAN-exposed).
</details>

<details>
<summary><strong>Day 3 — Passive & Active Reconnaissance (OSINT)</strong></summary>

```bash
cd ~/se-engagement

# 1. Capture HTTP response headers (reveals backend stack, PHP version, CI runner)
curl -i http://127.0.0.1:8081/ > recon/headers.txt

# 2. Discover hidden/disallowed paths and site structure
curl -s http://127.0.0.1:8081/robots.txt
curl -s http://127.0.0.1:8081/sitemap.xml

# 3. Extract metadata (internal usernames/titles) from published PDFs
exiftool recon/quarterly-report.pdf > recon/pdf-metadata.txt

# 4. Run passive OSINT baseline (expects 0 results for local .se-lab.test domain)
theHarvester -d target.se-lab.test -b crtsh -l 100

# 5. Decode Base64 debug comment discovered inside status.html source
echo "bmhhcnBlci1hZG06Z3JhZmFuYS1hZG1pbi1kZWJ1Zy0yMDI2LTA5" | base64 -d && echo
```
- `curl -i`: Downloads both headers and body; exposes server version (`PHP/7.4.29`) and build pipeline metadata.
- `robots.txt` / `sitemap.xml`: Reveals sensitive disallowed endpoints (e.g., `/config.php.bak`, `/deploy/`, `/monitoring/`).
- `exiftool`: Reads hidden PDF author/title tags that employees often forget to scrub.
- `theHarvester -b crtsh`: Verifies no real public certificate transparency records leak for the simulated lab domain.
- `base64 -d`: Decodes Base64-encoded strings (encoding, not encryption) left in HTML comments.
</details>

<details>
<summary><strong>Day 4 — Target Dossier & PII Redaction</strong></summary>

```bash
cd ~/se-engagement/dossier

# 1. Tokenize all raw names/emails into deterministic PERSONA_XXXXXXXX IDs
python3 redact.py

# 2. Verify zero raw PII leaked into the redacted dossier
grep -iE 'priya|kwame|lena|omar|dana|@target\.se-lab\.test' dossier-redacted.md || echo "clean"
```
- `redact.py`: Separates raw identities into an isolated local `redaction-key.csv` (destroyed on Day 10) while keeping role/attack context intact for analysis.
- `grep ... || echo "clean"`: Proves zero unredacted PII remains before any reporting or sharing.
</details>

<details>
<summary><strong>Day 5 — Influence Mapping & Pretext Scoring</strong></summary>

```bash
cd ~/se-engagement/pretext
cat influence-map.md
cat scoring.csv
cat selection.md
```
- **Purpose:** Maps Cialdini's psychological principles (*Authority*, *Urgency*, *Social Proof*) to each target role and quantitatively ranks candidate pretexts. Top 2 selected: **Vendor Invoice** (Finance, score `18`) and **GitLab Advisory** (DevOps, score `16`).
</details>

<details>
<summary><strong>Days 6–7 — GoPhish Setup, Campaign Execution & Export</strong></summary>

1. **GoPhish Admin UI (`https://127.0.0.1:3333`) Configuration:**
   - **Sending Profile:** `mailhog:1025` (internal `phish-net` SMTP — zero external delivery)
   - **Templates:** `Campaign-A` (Finance / Vendor Invoice) and `Campaign-B` (DevOps / GitLab Advisory) with `Add Tracking Image` enabled
   - **Landing Pages:** Mandatory `LAB SIMULATION` banner on both pages
2. **Archive Campaign Exports:**
```bash
echo "Exports complete: $(date)" >> ~/se-engagement/campaign/execution-log.md
ls -la ~/se-engagement/campaign/*.csv
```
- `execution-log.md`: Timestamps when simulated GoPhish CSV results were exported after MailHog verification.
</details>

<details>
<summary><strong>Day 8 — Funnel Analytics & A/B Statistical Testing</strong></summary>

```bash
cd ~/se-engagement/analytics
python3 funnel.py
cat funnel.json
cat ab-verdict.md
```
- `funnel.py`: Computes open → click → submit conversion rates, plots the funnel chart, and runs a two-proportion z-test to check whether Campaign A vs. Campaign B differs beyond random chance.
</details>

<details>
<summary><strong>Day 9 — Vishing Playbook & Kill-Chain Visualization</strong></summary>

```bash
cd ~/se-engagement/vishing

# Render Graphviz .dot kill-chain definition into a PNG diagram
dot -Tpng killchain.dot -o killchain.png
```
- `dot -Tpng`: Converts the structured attack-chain graph (mapped to MITRE `T1598.004` and `T1566.004`) into a visual diagram suitable for executive reporting.
</details>

<details>
<summary><strong>Day 10 — Executive Reporting, Lab Teardown & PII Destruction</strong></summary>

```bash
# 1. Force-remove all lab containers and the isolated Docker network
sudo docker rm -f meridian-target mailhog gophish 2>/dev/null || true
sudo docker network rm phish-net 2>/dev/null || true
sudo docker ps -a

# 2. Securely overwrite and delete raw PII files
shred -u ~/se-engagement/dossier/dossier-raw.md ~/se-engagement/dossier/redaction-key.csv

# 3. Verify destruction log
cat ~/se-engagement/report/data-destruction.md
```
- `docker rm -f` / `docker network rm`: Completely decommissions the simulated infrastructure and confirms zero lingering containers.
- `shred -u`: Overwrites raw synthetic PII files before unlinking them so they cannot be trivially recovered.
</details>

---

## Campaign Analytics Summary (Day 8)

| Campaign | Targets | Opened | Clicked | Submitted | Susceptibility Gap |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **A — Finance / Vendor Invoice** | 60 | 51 (85.0%) | 25 (41.7%) | 9 (15.0%) | 26.7% |
| **B — DevOps / GitLab Advisory** | 60 | 40 (66.7%) | 18 (30.0%) | 6 (10.0%) | 20.0% |

- **Statistical Verdict:** `z = 0.83` (not statistically significant at α = 0.05; ~686 targets per lure needed for 80% power).

---

## Vishing Kill Chain (Day 9)

- [View Vishing Kill Chain Diagram (killchain.png)](vishing/killchain.png)

[[vishing/killchain.png]](vishing/killchain.png)
