# Pretext Catalog — Meridian Outfitters (Day 5)
# LAB USE ONLY — Fictional targets (@target.se-lab.test / .example)

## Pretext 1, Vendor Invoice Payment-Detail Change
- Target: Priya Nair (Finance Lead)
- Sender: Kevin Ramirez, Cascade Freight Solutions <accounts@cascadefreightsolutions.example>
- Subject: URGENT: Please update payment details for Q3 invoice, batch 7284
- Body: 'Hi Priya, our banking partner rotated our routing information last week and we need to update our on-file details before the Q3 invoice batch clears on Friday. Please review the attached updated remittance form and confirm receipt so we can hold the wire until you have approved the new details. Thanks, Kevin.'
- CTA: Click a link (labeled 'attached remittance form') that goes to a simulated finance-portal login on 127.0.0.1:8080.
- Principle: Authority (Kevin represents a known vendor finance contact) + Urgency (Friday clearing deadline).
- Grounded in: Cascade Freight Solutions named as primary shipping vendor on about.html; Priya's invoice approval role from team.html.

## Pretext 2, GitLab Advisory, MFA Re-Enrollment
- Target: Kwame Osei (Software Engineer)
- Sender: GitLab Security <security-notifications@gitlab.example>
- Subject: Action required, MFA re-enrollment for kosei on gitlab.target.se-lab.test
- Body: 'Hi Kwame, as part of our quarterly MFA rotation, all committer accounts on gitlab.target.se-lab.test are being re-enrolled this week. Please complete re-enrollment before Sunday to avoid loss of push access. Existing MFA tokens will be invalidated Monday morning.'
- CTA: Click a link (labeled 'complete re-enrollment') that goes to a simulated GitLab login on 127.0.0.1:8080.
- Principle: Social Proof (all committers, not just you) + Urgency (Sunday deadline).
- Grounded in: GitLab handle 'kosei' from team.html; GitLab CI from X-Build-Pipeline header; gitlab.target.se-lab.test subdomain from status.html.

## Pretext 3, Legacy Admin Account Sunset Notice
- Target: nharper-adm (admin username from PDF metadata)
- Sender: IT Operations <ops-alerts@target.se-lab.test>
- Subject: Legacy admin account nharper-adm scheduled for decommission
- Body: 'The nharper-adm account on portal-admin.target.se-lab.test is scheduled for decommission on Friday as part of the deprecated-service cleanup. If this account is still needed, please confirm via the portal so we can extend the retention window.'
- CTA: Click a link to confirm retention (goes to a simulated admin login on 127.0.0.1:8080).
- Principle: Loss aversion / Urgency + Authority (from IT Operations).
- Grounded in: nharper-adm username from PDF metadata (Phase 3.3); portal-admin.target.se-lab.test and ops-alerts@ from status.html and config.php.bak.

## Pretext 4, HR Benefits Enrollment Reminder
- Target: Lena Fisher (HR Manager)
- Sender: Meridian People Ops <benefits@target.se-lab.test>
- Subject: Q4 Benefits Portal Sync — HR Administrator Verification Required
- Body: 'Hi Lena, our quarterly benefits portal sync requires HR administrator confirmation before open enrollment notices go out on Monday. Please verify your HR portal access so employee enrollment records remain synced.'
- CTA: Click a link to verify HR portal access on 127.0.0.1:8080.
- Principle: Commitment/Consistency + Reciprocity (routine HR administrative duty).
- Grounded in: Lena Fisher's benefits enrollment role from team.html and HR contact listing on about.html.
EOF
