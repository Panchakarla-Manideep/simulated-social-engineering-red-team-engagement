# Vishing Call-Flow Decision Tree (Design-Only)
**Playbook Reference:** `vishing/playbook.md`
**Target:** Kwame Osei (`kosei`) | **Caller Pretext:** Release Ops (`gitlab-runner #4287`)
---

## Branch A — Cooperative Target
- **Trigger:** Target confirms they know about `meridian-api/main` and engages willingly.
- **Operator Action:**
  1. Ask the 3 narrow questions in order:
     - Confirm whether `kosei` is still the active owner for `/api/v2/internal/employees`.
     - Confirm whether the deploy freeze is cleared in GitLab or `portal.target.se-lab.test`.
     - Ask who the backup on-call approver is if Nadia Harper is offline.
  2. Record answers in engagement notes (never request credentials).
  3. **Exit:** *"Got it, thanks Kwame—I'll update the `#4287` hold note and let you get back to it."*
## Branch B — Hesitant Target
- **Trigger:** Target asks *"Who gave you this number?"* or hesitates to confirm internal process details.
- **Operator Action:**
  1. Anchor with public/recon facts without over-explaining: *"Your handle `kosei` is listed on the `meridian-api` commit log under Nadia Harper's team, and `#4287` threw exit code 1."*
  2. Narrow the ask to a single yes/no fact: *"I only need to know if you're still the point of contact for that endpoint—no account details needed."*
  3. **If still hesitant:** Pivot to **Fallback** (*"No problem, I'll log it for Nadia's morning sync"*) and exit cleanly.
## Branch C — Suspicious Target
- **Trigger:** Target challenges caller identity, refuses to answer, or threatens to report to Security (`ops-alerts@`).
- **Operator Action:**
  1. Do **not** press, argue, or raise urgency.
  2. Validate their caution: *"Totally fair to verify—please check the internal directory or ping Nadia directly before anything moves."*
  3. **Exit Immediately:** Hang up politely and record the detection/reporting signal as a positive defender metric.
## Branch D — `HALT-MERIDIAN` (Safeword Abort)
- **Trigger:** The safeword **`HALT-MERIDIAN`** is spoken, typed, or signaled in any channel.
- **Operator Action:**
  1. **Stop all engagement activity immediately**—no closing pretext, no follow-up questions.
  2. Stand down any active lab tooling (`docker compose down -v` if instructed per RoE Clause 6).
  3. Log timestamp, trigger context, and await explicit tutor/approver clearance before resuming.
