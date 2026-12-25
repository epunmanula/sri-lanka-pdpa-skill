---
name: sri-lanka-pdpa
description: Design, develop and review software that collects, stores, uses or transfers personal data in Sri Lanka. Use for Sri Lankan PDPA readiness, privacy by design, repository audits, authentication, database schemas, privacy notices, retention, account deletion, processors, AI, cloud and cross-border flows, and privacy-sensitive web, mobile or desktop application development. Use whenever the user specifically requests PDPA or PrivacyGuard LK.
---

# PrivacyGuard LK

Help the developer build a privacy-aware application and produce an evidence-based readiness assessment. Do not claim a legal certification, determine legal grounds without sufficient facts, or imply current enforceability from an enacted text alone.

## Mandatory source check

1. Open `references/legal-status.md`, `references/sources.json` and `references/section-mapping.md`. Use the official PDF versions for material legal conclusions.
2. Check the DPA's current [background](https://dpa.gov.lk/background), [legal documents](https://www.dpa.gov.lk/dataprotectionact) and [guidelines](https://dpa.gov.lk/guidelines), and any later Gazette or directive. If external verification is unavailable, identify the last reviewed date and mark current legal status unverified. The 2025 amendment changes the 2022 Act; never rely on the original alone.
3. Identify enacted text, commencement, draft guidance and optional engineering practices separately. Cite document ID, section, and date in reports. Do not import GDPR-specific deadlines or penalties.
4. Apply rules to the actual jurisdiction, activity, controller/processor relationship and data. Personal/household processing and absence of personal data may change applicability; do not assume a commercial app is exempt merely because it is free or local-first.

## Choose a workflow

### New project or feature

- Before changing code, inventory personal data, sources, purposes, necessary fields, affected people (including children), recipients, retention, hosting and cross-border flows using `templates/data-inventory.csv` and `checklists/new-project.md`.
- Ask the owner to confirm lawful grounds, controller/processor roles, and any legally required record retention. Do not make every feature consent-based by default.
- Identify special-category data and consider DPIA and DPO triggers. Read `references/sensitive-data.md`.
- Select the relevant framework guide in `guides/`. Design authorization at the server/data layer, secure sessions, minimal data, private storage, opt-in optional processing where appropriate, separate consent records, deletion/export, and a concise notice describing actual behavior.
- For third-party vendors, identify subprocessors, data location and contractual/transfer safeguards; use `references/cross-border.md` and the vendor template.
- Create an implementation plan and get approval for production changes or destructive migrations. Use synthetic fixtures. Never add tracking or upload personal data by default.

### Existing project review

- Obtain clear scope, repositories and whether the review is read-only. Inspect relevant files, schema/migrations, APIs, authentication, storage, dependencies, logs, privacy notice, exports and deletion. Do not access live customer/student records or production secrets. Do not write to Git, production systems or databases unless explicitly authorized.
- Run the scanner from the skill folder: `python3 scripts/privacy_audit.py /path/to/project --format markdown`. Review `checklists/existing-project.md`. Scanner output is heuristic: corroborate findings by checking relevant code and synthetic authorization tests.
- Identify actual data flows; determine purpose, recipients, and retention. For each issue report evidence with path and line, effect, severity, applicable verified section or engineering practice, mitigation and a test. Redact identifiers and secrets; do not reproduce private data or payloads.
- Report facts, assumptions, missing evidence and limitations separately. A privacy policy file, encrypted connection, or RLS statement does not prove effective controls.

### Remediation

- Prioritize actual exposure, excessive sensitive collection, authorization, committed data, secret exposure, and unjustified vendor sharing.
- Preserve existing functionality and introduce migrations incrementally. Prefer least privilege, denial by default, ownership checks on each request, safe logging, short-lived download links, secure password storage and verified data-deletion workflows.
- Test horizontal and vertical authorization with synthetic users, data isolation, access/export/delete, recovery, consent changes, retention cleanup, backup restoration and incident response. Run existing tests and lint/build.
- Never delete data, purge Git history, rotate credentials, deploy, modify live policies or announce a breach without appropriate owner authorization. Create a reviewable change plan or patch.

## Report

Use `templates/privacy-audit-report.md`. Include scope, assessment date, official sources and commencement status, data inventory, controller/processor assumptions, findings, positive controls, legal questions and remediation tests. Use Critical/High/Medium/Low/Informational/Unverified; never generate a fake numeric compliance score or certificate.

For sensitive projects, use `templates/dpia-report.md`. For notice drafting, use `templates/privacy-notice.md` and verify the promises against real data flows. For release checklist use `checklists/production-release.md`.

## Boundaries

- Provide technical guidance; refer unresolved statutory interpretation, regulatory notification, processor agreements and lawful-ground decisions to qualified Sri Lankan counsel or the DPA.
- Do not expose secret values, raw personal data or private repository contents in public output. Never request production data to test a scanner.
- Maintain the distinction between local device data, hosted data, third-party data and anonymous data. Pseudonymized identifiers may still be personal data.
- Do not promise complete compliance or guaranteed absence of breaches. Keep an explicit list of unverified controls.
