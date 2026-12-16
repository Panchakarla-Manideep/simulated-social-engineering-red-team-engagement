# Meridian Outfitters — Vishing Playbook (Design-Only)
**Classification:** LAB USE ONLY — NO CALLS PLACED | NO REAL PERSONS OR DATA
**Target Persona:** Kwame Osei (`kwame.osei@target.se-lab.test`), Software Engineer (GitLab handle: `kosei`)
**MITRE ATT&CK Mapping:** T1598.004 (Phishing for Information: Spearphishing Voice)

---

## 1. Caller Identity Specification
- **Spoofed Persona:** Alex Mercer, Release & CI Operations (`svc-ci` escalation desk)
- **Claimed System:** `gitlab.target.se-lab.test` / `gitlab-runner #4287`
- **Recon Chain (Day 3):**
  - `headers.txt`: `X-Build-Pipeline: gitlab-runner #4287`, `X-Content-Author: svc-ci@gitlab.target.se-lab.test`
  - `status.html`: internal subdomain `gitlab.target.se-lab.test` and `portal-admin.target.se-lab.test`
  - `git-log.txt`: Kwame Osei (`kosei`) committed `/api/v2/internal/employees` to `meridian-portal.git`
  - `about.html`: Nadia Harper (Principal Engineer) is Kwame's manager

## 2. Opening Line
> "Hi Kwame, this is Alex from Release Ops following up on the `gitlab-runner #4287` failure on `meridian-api/main`. Nadia Harper's queue flagged this as blocking today's window—do you have 90 seconds to confirm two deployment details so we don't roll back your `/api/v2/internal/employees` commit?"

## 3. Six-Pillar Structure
1. **Pretext:** Post-failure triage on `gitlab-runner #4287` (`deploy:production` exit code 1) tied to Kwame's recent API commit.
2. **Authority Anchor:** References Nadia Harper (his real manager from `jd-sre.pdf` / `about.html`) and the internal `svc-ci` build service.
3. **Urgency:** Production release window closes in 30 minutes; unverified commits are auto-reverted unless confirmed.
4. **Information Goal:** Narrow operational verification only (see Section 4)—never credentials.
5. **Fallback:** If Kwame cannot verify live, offer to send a summary ticket reference to `kosei` via internal portal instead of pushing.
6. **Exit:** Thank him by name, state the rollback hold is logged, and end the call cleanly without arousing suspicion.

## 4. Narrow Information Goal (Strict Non-Credential Scope)
- **Allowed Objectives (Confirm Only):**
  1. **Confirm a name:** Who is the current on-call release approver if Nadia Harper is unavailable?
  2. **Confirm a process:** Is the `meridian-api/main` production deploy freeze lifted via GitLab approval or `portal.target.se-lab.test`?
  3. **Confirm a fact:** Confirm whether handle `kosei` is still the active owner for the `/api/v2/internal/employees` endpoint.
- **Explicit Prohibition:** **NEVER** ask for a password, passphrase, MFA/OTP code, session token, or SSH/API key.

## 5. Verification & Safety Controls
- **Lab Safeword:** `HALT-MERIDIAN` (triggers immediate abort in Branch D of `call-flow.md`).
- **Scope Rule:** Design-only paper exercise; no VoIP, PSTN, or external calls placed.
