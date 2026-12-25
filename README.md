<div align="center">

# 🛡️ PrivacyGuard LK

**Sri Lanka PDPA Developer Agent Skill**

Privacy-by-design workflows, official legal references, and a local repository audit toolkit.

[![License: MIT](https://img.shields.io/badge/License-MIT-16a34a.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-2563eb.svg)](scripts/privacy_audit.py)
[![Validate](https://github.com/epunmanula/sri-lanka-pdpa-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/epunmanula/sri-lanka-pdpa-skill/actions/workflows/validate.yml)

[English](README.md) · [සිංහල](README.si.md) · [Agent Skill](SKILL.md) · [Official sources](references/sources.json)

Built by **[Epun Manula](https://www.epunmanula.com/) · EmmE Labs**

</div>

## Why PrivacyGuard LK?

Build software with privacy as a design requirement, not as a last-minute privacy policy. This community resource helps Sri Lankan developers and coding agents use the Personal Data Protection Act (PDPA), its amendments and official commencement orders when planning and reviewing websites, SaaS, mobile apps, databases, browser extensions and AI systems.

**Independent technical guidance, not official DPA guidance or legal certification.** See [DISCLAIMER](DISCLAIMER.md).

## Legal status snapshot

**Review date: 25 December 2026.** The DPA's latest published status reviewed here states that parts V, VI, VIII, IX and X are in operation, while Gazette No. 2498/16 schedules sections 2 and 3 and parts I and III for **1 January 2027**. Parts II, IV and VII had no appointed commencement dates in the DPA's stated 16 November 2026 status. Check for later orders before every consequential legal conclusion. Do not confuse this with commencement of the entire Act.

Read [legal status](references/legal-status.md) and [section-to-control mapping](references/section-mapping.md).

## Quick start

### Use as an Agent Skill

Clone the entire folder because SKILL.md references companion files.

```bash
git clone https://github.com/epunmanula/sri-lanka-pdpa-skill.git
cd sri-lanka-pdpa-skill
python3 scripts/validate_skill.py
python3 scripts/validate_sources.py
```

Import the folder using your coding agent's supported Agent Skill installation flow, or make the complete repo available to your agent and explicitly reference `SKILL.md`. Installation paths and automatic discovery vary between agents. Do not copy only SKILL.md and lose references. This repository does not claim verified automatic installation for every agent.

Example prompts:

- "Use PrivacyGuard LK to review my Next.js and Supabase app. Read-only audit, no production access."
- "Use PrivacyGuard LK to design a student portal with privacy by design before writing migrations."
- "Use PrivacyGuard LK to map personal data collected by my website and generate a truthful draft privacy notice."
- "Review the data transfer risks of my AI assistant and list questions for the controller."

### Run the local scanner

Requires Python 3.10+; no third-party packages. It reads files only and does not send them anywhere.

```bash
python3 scripts/privacy_audit.py /path/to/project --format markdown
python3 scripts/privacy_audit.py /path/to/project --format json
```

Save output privately if needed. The scanner is heuristic, does not test running services, and may miss real issues or flag safe code. It never intends to emit matched raw secret or personal-data values. File paths are partially redacted; review any output before sharing. Never run it on an unauthorized project. The scan is not a legal conclusion.

## Workflow

```mermaid
flowchart TD
    A[New or existing project] --> B[Verify latest official legal sources]
    B --> C[Map personal data and controller / processor roles]
    C --> D[Review lawful grounds, retention, security, transfers]
    D --> E[Read-only scan and manual evidence review]
    E --> F[Prioritized remediation and synthetic tests]
    F --> G[Human-reviewed release decision]
    G --> H[Monitor changes and review again]
```

## What's included

| Area | Files |
|---|---|
| Agent instructions | [SKILL.md](SKILL.md), [agents metadata](agents/openai.yaml) |
| Legal references | [legal framework](references/legal-framework.md), [official source manifest](references/sources.json), [PDF collection](references/official/) |
| Framework guides | [Next.js](guides/nextjs.md), [React/Vite](guides/react-vite.md), [Supabase](guides/supabase.md), [Firebase](guides/firebase.md), [Node.js](guides/nodejs.md), [mobile](guides/mobile-apps.md), [desktop](guides/desktop-apps.md), [extensions](guides/browser-extensions.md), [AI](guides/ai-applications.md) |
| Industry guides | [education](guides/education-platforms.md), [ecommerce](guides/ecommerce.md), [health](guides/health-applications.md), [finance](guides/financial-applications.md) |
| Checklists | [new projects](checklists/new-project.md), [existing projects](checklists/existing-project.md), [release review](checklists/production-release.md), [database review](checklists/database-security.md), [privacy impact](checklists/privacy-impact.md) |
| Templates | [audit report](templates/privacy-audit-report.md), [inventory](templates/data-inventory.csv), [privacy notice](templates/privacy-notice.md), [DPIA](templates/dpia-report.md), [retention](templates/data-retention-policy.md), [consent](templates/consent-record.md), [incident response](templates/incident-response.md), [vendor register](templates/vendor-register.md), [agreement checklist](templates/processing-agreement-checklist.md) |
| Examples | [Next.js/Supabase](examples/nextjs-supabase/), [student portal](examples/student-portal/), [ecommerce](examples/ecommerce/), [AI assistant](examples/ai-chatbot/) |
| Tooling | [scanner](scripts/privacy_audit.py), [source downloader](scripts/download_references.py), [hash validator](scripts/validate_sources.py), [tests](tests/) |

## Official documents

The repository includes thirteen unmodified, pinned PDF copies, with official URLs, SHA-256 digests, language, and retrieval dates in the [source manifest](references/sources.json).

| Document | Languages / copy |
|---|---|
| Act No. 9 of 2022 | [EN](references/official/pdpa-2022-en.pdf) · [SI](references/official/pdpa-2022-si.pdf) · [TA](references/official/pdpa-2022-ta.pdf) |
| Amendment No. 22 of 2025 | [EN](references/official/amendment-2025-en.pdf) · [SI](references/official/amendment-2025-si.pdf) · [TA](references/official/amendment-2025-ta.pdf) |
| Gazette No. 2498/16 | [EN](references/official/gazette-2498-16-en.pdf) · [SI](references/official/gazette-2498-16-si.pdf) · [TA](references/official/gazette-2498-16-ta.pdf) |
| Gazette No. 2427/34 | [EN](references/official/gazette-2427-34-en.pdf) |
| Gazette No. 2366/08 | [EN](references/official/gazette-2366-08-en.pdf) |
| Gazette No. 2341/59 | [EN](references/official/gazette-2341-59-en.pdf) |
| Cross-border directive No. 1 of 2026 | [EN](references/official/cross-border-2026-en.pdf) |

Verify all copies offline using `python3 scripts/validate_sources.py`. The downloader restores missing pinned PDFs from approved official HTTPS hosts and refuses mismatched hashes; maintainers should review source changes manually. Official documents are not represented as MIT-licensed works; see [document notice](references/official/README.md).

Official resources: [DPA legal texts](https://www.dpa.gov.lk/dataprotectionact) · [Guidelines and drafts](https://dpa.gov.lk/guidelines) · [Status](https://dpa.gov.lk/background) · [Gazette](https://www.documents.gov.lk/).

## Tests and limitations

```bash
python3 scripts/validate_skill.py
python3 scripts/validate_sources.py
python3 -m unittest discover -s tests -v
```

This skill does not replace legal counsel, DPIAs, actual authorization tests, a vendor contract review or a professional audit. No compliance percentage, certificate or guarantee is issued. The examples are illustrative, not drop-in production systems.

## Contribute

Help maintain Sri Lanka-specific privacy engineering knowledge. Read [CONTRIBUTING](CONTRIBUTING.md), [SECURITY](SECURITY.md) and [CHANGELOG](CHANGELOG.md). Never commit private compliance reports, real personal data, secrets, or customer code.

**License:** [MIT](LICENSE) for the original code and guides. Official legal books remain attributed to their public issuing authority.
