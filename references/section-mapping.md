# Section-to-control mapping

Use with `legal-status.md`. Below are design prompts, not assertions that every control is presently mandated in every context.

| Provision | Review question | Engineering evidence |
|---|---|---|
| s2–3 | Is this activity within scope? | documented data flows, controller/processor roles and jurisdiction |
| s5, Schedules I–III | What ground supports each purpose? Is special data involved? | purpose register, lawful-ground decision, evidence for consent where used |
| s6 | Is use compatible with stated purpose? | endpoint and vendor purpose map |
| s7 | Is each field necessary? | minimal schema and form review |
| s8 | Can inaccuracies be corrected? | validated update flow; audit evidence |
| s9 | How long is identification necessary? | retention schedule, verified jobs and exceptions |
| s10 | Is confidentiality and integrity protected? | authorization tests, encryption, secrets management |
| s11, Schedule V | Is processing transparent? | accurate, accessible notices with contact and disclosures |
| s12 | Can the controller demonstrate accountability? | documented controls, inventories, oversight, assessments |
| ss13–19 | Are rights workflows designed and ready? | request log, identity verification, review, correction/erasure/objection paths; check commencement |
| s20 (amended) | Is DPO appointment required? | documented trigger assessment and contact/role if applicable |
| ss21–22 | Are processors controlled? | scoped contract, instructions, access, subprocessors and return/deletion |
| s23 | Is personal data breach response prepared? | incident plan, evidence, rule verification, notification review |
| ss24–25 (amended) | Is a DPIA/risk assessment required? | assessed high-risk activities, safeguards, residual risk |
| s26 (replaced) | Are cross-border flows appropriately protected? | provider, destination, transfer instrument, assessment and evidence |

A technical recommendation (e.g., short-lived signed URLs, RLS, secure cookies) is a way to address an objective: it is not a quoted statutory prescription.

Primary references: pdpa-2022-en, amendment-2025-en, gazette-2498-16-en, cross-border-2026-en. See `sources.json`.
