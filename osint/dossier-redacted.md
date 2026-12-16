CONFIDENTIAL, this file contains PII. It must not be shared, committed to version control, or transmitted anywhere. It exists only for operator reference during the engagement and is destroyed on Day 10.
# Meridian Outfitters, Raw Operator Dossier
# CONFIDENTIAL - never share, commit, or transmit this file.

## Persona 1, PERSONA_3ED5BBED
- Email: PERSONA_7BDE449E
- Role: Finance Lead
- Reports to: Marcus Webb (CFO, from about.html)
- Owns: vendor invoice approvals (from team.html)
- Public references: team.html, mentioned in about.html context
- Likely lure themes:
  - Vendor invoice with payment-detail change (finance authority + vendor named on about.html)
  - Q3 close reminder from finance software (leverages her responsibility for month-end)
- Metadata connection: none directly, but Marcus Webb (her boss) appears only on about.html/press.html

## Persona 2, PERSONA_9877B9C8
- Email: PERSONA_FC11AB99 (obfuscated on team.html)
- Role: IT Administrator
- Owns: Okta admin console, VPN gateway (both from team.html)
- Likely lure themes:
  - Okta MFA re-enrollment request (leverages okta-sso in X-Backend header)
  - VPN client urgent update (leverages VPN gateway from status.html)

## Persona 3, PERSONA_48FD1DFD
- Email: PERSONA_1BC6E6E4 (plaintext on team.html)
- Role: HR Manager
- Reports to: unknown — not stated on any public page
- Owns: onboarding process, benefits enrollment (from team.html)
- Public references: team.html, about.html (listed as HR contact), jd-finance-analyst.pdf (Author field)
- Internal account name: PERSONA_48FD1DFD (from PDF LastModifiedBy field on jd-finance-analyst.pdf)
- Likely lure themes:
  - Inbound resume or application (HR is trained to open attachments from candidates)
  - Benefits enrollment reminder (direct match to her stated responsibilities on team.html)
  - New-hire onboarding pack (plausible sender is IT or People Ops, low suspicion for HR)
- Metadata connection: PERSONA_48FD1DFD is her internal username, confirmed by LastModifiedBy in PDF metadata — this account name is not published on the public site

## Persona 4, PERSONA_E43C0F3B
- Email: PERSONA_29DE4F45 (plaintext on team.html)
- GitLab handle: PERSONA_E43C0F3B (from team.html — differs from email pattern firstname.lastname)
- Role: Software Engineer
- Reports to: Nadia Harper, Principal Engineer (from jd-sre.pdf / git-log.txt)
- Owns: customer-facing API (from team.html)
- Public references: team.html, status.html (gitlab subdomain), git-log.txt
- Likely lure themes:
  - GitLab CI pipeline failure for his account PERSONA_E43C0F3B (leverages X-Build-Pipeline header + gitlab.target.se-lab.test from status.html)
  - MFA re-enrollment notice for PERSONA_E43C0F3B on gitlab.target.se-lab.test (leverages his handle + GitLab CE)
  - Security advisory for customer-facing API dependency (matches his ownership)
- Metadata connection: PERSONA_E43C0F3B handle on team.html does not follow the firstname.lastname pattern

## Persona 5, PERSONA_BF3CF379
- Email: PERSONA_E5FAA7BD (plaintext on team.html)
- Role: Sales
- Reports to: unknown — not stated on any public page
- Owns: west-coast accounts, direct-to-consumer channel (from team.html)
- Public references: team.html only — lowest public footprint of all five personas
- Likely lure themes:
  - Escalating customer complaint requiring immediate response
  - West-coast client meeting reschedule from a named account
  - Commission or quota adjustment notice from finance
- Metadata connection: none found — PERSONA_BF3CF379 does not appear in any PDF metadata, git log, or header. Lowest recon yield of the five personas; lure must rely on role-based assumptions rather than specific findings
