# GoPhish Asset Inventory (Day 6)

## Sending Profile
- **Name:** MailHog-Sink
- **Interface Type:** SMTP
- **From:** security@target.se-lab.test
- **Host:** mailhog:1025 (over isolated phish-net Docker network)

## User Group
- **Name:** meridian-personas (5 targets from targets.json)

| First Name | Last Name | Email | Position |
|---|---|---|---|
| Priya | Nair | priya.nair@target.se-lab.test | Finance Lead |
| Omar | Reyes | omar.reyes@target.se-lab.test | IT Administrator |
| Lena | Fisher | lena.fisher@target.se-lab.test | HR Manager |
| Kwame | Osei | kwame.osei@target.se-lab.test | Software Engineer |
| Dana | Brooks | dana.brooks@target.se-lab.test | Sales |

## Email Templates
| Name | Subject / Theme | Tracking |
|---|---|---|
| Campaign-A | Lure A (Vendor Invoice / Finance simulation) | `{{.URL}}`, `{{.Tracker}}` |
| Campaign-B | Lure B (GitLab CI / MFA simulation) | `{{.URL}}`, `{{.Tracker}}` |

## Landing Pages
| Name | Theme | Safety Banner |
|---|---|---|
| Campaign-A-Landing | Simulated portal (Lure A) | `LAB SIMULATION` banner at top |
| Campaign-B-Landing | Simulated portal (Lure B) | `LAB SIMULATION` banner at top |
