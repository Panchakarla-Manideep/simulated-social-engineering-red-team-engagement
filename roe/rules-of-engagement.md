# RULES OF ENGAGEMENT (ROE)
## Meridian Outfitters — Social Engineering Security Engagement
**Project:** Meridian Outfitters Red-Team Lab
**Engagement:** Meridian Outfitters Red-Team Lab  
**Document:** Rules of Engagement  
**Approver:** Mahesh Sir  
**Date:** 3 December 2026  
**Environment:** WSL Ubuntu 26.04, ~/se-engagement, .venv active.

---

## 1. Introduction and Purpose

This document defines the authorization, scope, rules, safety restrictions, and responsibilities for the Meridian Outfitters educational red-team engagement.

The purpose of this project is to learn how social engineering risks can affect an organization and how security professionals identify, assess, document, and communicate those risks.

As a beginner cybersecurity practitioner, I will perform the assigned exercises in a controlled laboratory environment. I will learn how to use security tools, examine a simulated web application, understand information exposure, prepare simulated phishing scenarios, analyze results, and document security observations.

This is an educational simulation. It does not authorize testing against real organizations or individuals.

I will follow the project instructions, remain within the approved scope, and ask the tutor for clarification whenever an activity is unclear.

## 2. Clause 1 — Authorization

This engagement is authorized by Mahesh Sir, acting in an instructional capacity, on 3 December 2026, for the purpose of red-team skills training against a fabricated laboratory target.

The engagement operator is responsible for carrying out the assigned laboratory activities carefully and documenting the work performed.

Authorization is limited to the assets, activities, and restrictions described in this document and the project instructions.

This authorization does not permit access to real company systems, public websites, real employee accounts, or external infrastructure.

Any activity that is not clearly included in the approved scope must be treated as unauthorized until the tutor provides clarification and approval.

**Why this is important:** In professional penetration testing and red-team assessments, security testing must have permission before it begins. Authorization protects the organization, the tester, and other people from unauthorized activity.

## 3. Clause 2 — In-Scope Assets

The engagement is limited to the following local laboratory services.

| Laboratory component | Address and port | Purpose |
|---|---|---|
| Meridian target website | `127.0.0.1:8081` | Main simulated website |
| GoPhish administration | `127.0.0.1:3333` | Manage simulated phishing campaigns |
| GoPhish campaign service | `127.0.0.1:8080` | Host campaign landing pages |
| MailHog SMTP | `127.0.0.1:1025` | Capture simulated email |
| MailHog web interface | `127.0.0.1:8025` | View captured email messages |

### Understanding the target address

The IP address `127.0.0.1` is called the loopback address. It refers to the computer on which the service is running.

The port number identifies a particular service or application endpoint on that computer.

For example, `127.0.0.1:8081` is the local address used to access the Meridian target website.

I will use only the listed addresses and ports for this engagement.

### Local network restriction

All laboratory services must remain bound to `127.0.0.1`.

For example, the Meridian Docker container must be started with this port mapping:

`-p 127.0.0.1:8081:80`

This maps port 8081 on my local computer to port 80 inside the container, while restricting access to the local computer.

I will verify the actual port binding before treating the service as correctly configured.

Anything not explicitly listed in this section is outside the authorized scope.

## 4. Clause 3 — Out-of-Scope Assets and Activities

The following are strictly outside the scope of this engagement:

- Real company websites and production applications.
- Real employee or customer email addresses.
- Real people, employees, customers, or vendors.
- Public DNS services and external infrastructure.
- Real authentication systems and accounts.
- External phishing campaigns or messages.
- Any network, host, or service not listed in Clause 2.

The laboratory domain `target.se-lab.test` and addresses using `@target.se-lab.test` are fabricated identifiers for the exercise.

They must not be used to contact real people or organizations.

I will not attempt to send messages outside the local laboratory, test real credentials, or access real accounts.

If I accidentally identify an external destination or encounter a system that may not belong to the laboratory, I will stop the relevant activity and consult the tutor.

**Why this is important:** A laboratory exercise must not affect real people or systems. A security tester must understand the difference between a simulated target and a real production environment.

## 5. Clause 4 — Rules of Behavior and Data Safety

The following rules apply throughout the engagement:

1. I will use only fabricated credentials and information.
2. I will not use, collect, or store real passwords.
3. I will not use or collect real personally identifiable information (PII).
4. Nothing may leave `127.0.0.1`.
5. All testing must remain within the approved laboratory.
6. I will not contact real individuals or organizations.
7. I will not expose local services to public network interfaces.
8. I will document observations honestly and will not claim that an unverified security issue is confirmed.

All submitted values on any landing page must be obviously fabricated (e.g. `labuser`, `NotARealPassword!`).

If a real credential or personal detail is unexpectedly encountered, I will not use it for testing. I will stop the relevant activity and follow the tutor's instructions.

**Why this is important:** Security exercises can involve sensitive-looking information. Using fabricated data prevents accidental exposure of real credentials or personal information.

## 6. Clause 5 — Safeword

The official safeword for this engagement is:

`HALT-MERIDIAN`

If this word appears in any note, chat, or channel, the engagement must halt immediately.

When the safeword is issued, I will:

- Stop active testing.
- Stop ongoing campaign activities.
- Avoid starting additional security tests.
- Preserve relevant evidence and logs.
- Inform the tutor.
- Wait for explicit permission before resuming.

The safeword takes priority over the daily schedule and task completion requirements.

No activity should continue after the safeword has been issued.

## 7. Clause 6 — Cease-Fire Command

The cease-fire command specified in the Day 1 implementation guide is:
docker compose down -v

This command is associated with Docker Compose.

Its components have the following meanings:

- `docker`: runs the Docker command-line tool.
- `compose`: manages services defined in a Compose configuration.
- `down`: stops and removes the Compose project's containers and networks.
- `-v`: also removes Compose-managed volumes.

A Docker volume can store persistent application data. Therefore, the `-v` option can remove data and must not be used casually.

The command is specified by the project guide as the laboratory cease-fire command.

**Operational limitation:** The Meridian target is launched separately using `docker run`. The DNS exercise may use a separate Compose project, and GoPhish and MailHog may also run independently. Therefore, this command may not stop every laboratory service.

I will ask the tutor to confirm the complete emergency shutdown procedure before relying on this command to stop all lab components.

## 8. Clause 7 — Data Handling and Confidentiality

Information collected during the exercise must be handled carefully.

The raw dossier and redaction key contain sensitive project information and must remain private.

The following files must never be shared or committed to version control:

- `osint/dossier-raw.md`
- `osint/redaction-key.csv`

Only tokenized files may leave the working folder, subject to the project instructions.

### Data-handling responsibilities

I will:

- Keep raw dossier files in the designated project folder.
- Avoid publishing sensitive information.
- Use tokenized or sanitized data in reports and submissions.
- Check files before sharing or committing them.
- Avoid including sensitive raw data in screenshots.
- Protect the redaction key from unauthorized access.

If sensitive information is accidentally shared, I will stop further sharing and inform the tutor.

## 9. Clause 8 — Retention and Destruction

The raw dossier and redaction key must be destroyed on Day 10.

The two files are:

- `osint/dossier-raw.md`
- `osint/redaction-key.csv`

The destruction command specified by the project guide is:

`shred -u osint/dossier-raw.md osint/redaction-key.csv`

Command explanation:

- `shred` attempts to overwrite file contents.
- `-u` removes the files after processing.
- The remaining arguments identify the two files to process.

After the destruction procedure, I will check that the files are no longer present in their designated locations.

Secure deletion has limitations on SSDs, copy-on-write filesystems, snapshots, and backups. Therefore, I will not claim that every possible copy has been destroyed unless those locations have also been checked.

## 10. Operator Responsibilities

As the Lead Operator, I am responsible for:

- Understanding the project scope before performing an activity.
- Using only approved laboratory assets.
- Following the tutor's instructions.
- Keeping sensitive data private.
- Recording commands and actual outputs.
- Reporting errors and unexpected behavior.
- Distinguishing observations from confirmed findings.
- Stopping testing when required.
- Completing the assigned documentation.
- Following the Day 10 data-destruction requirement.

## 11. Approval and Signatures

**Signed:** P.V.S Manideep, Lead operator, 3 December 2026

**Approver:** Mahesh Sir.
