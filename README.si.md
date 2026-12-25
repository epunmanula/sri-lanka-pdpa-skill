# 🛡️ PrivacyGuard LK — සිංහල

**ශ්‍රී ලංකාවේ PDPA නීති රාමුවට අදාළ software development Agent Skill එකක්.**

Epun Manula / EmmE Labs විසින් පවත්වාගෙන යාමට සකස් කළ independent open-source project එකකි. මෙය DPA නිල සේවාවක්, නීති උපදෙස් හෝ compliance certificate එකක් නොවේ.

## මෙය භාවිත කළ හැකි දේවල්

- අලුත් web apps, mobile apps සහ SaaS systems නිර්මාණය කිරීමට පෙර personal data flow එක සැලසුම් කිරීම.
- Existing codebase එකක read-only privacy/security review එකක් කිරීම.
- අවශ්‍ය අවම දත්ත පමණක් ලබාගැනීම, authentication, authorization, database security, deletion සහ retention සැලසුම් කිරීම.
- විදේශීය cloud hosting සහ AI API data transfers සලකා බැලීම.
- නිල නීතිමය references භාවිත කර privacy notice, data inventory, DPIA හා remediation report templates සකස් කිරීම.

## නීතියේ තත්ත්වය

2026 දෙසැම්බර් 25 දින සමාලෝචනය කළ DPA පිටුවේ 2026 නොවැම්බර් 16 තත්ත්වයට අනුව, 2027 ජනවාරි 1 සිට Sections 2, 3 සහ Parts I, III ක්‍රියාත්මක වීමට නියමිතයි. මෙය සම්පූර්ණ පනතම ක්‍රියාත්මක වන දිනය නොවේ. අනෙක් කොටස් සඳහා පසුව Gazette පත්‍ර පරීක්ෂා කරන්න. [Legal status](references/legal-status.md) සහ [නිල මූලාශ්‍ර](references/sources.json) බලන්න.

## නිල පනත් PDF files

- [2022 PDPA පනත — සිංහල](references/official/pdpa-2022-si.pdf)
- [2025 සංශෝධන පනත — සිංහල](references/official/amendment-2025-si.pdf)
- [2026 Gazette — සිංහල](references/official/gazette-2498-16-si.pdf)
- [සියලු PDF පිටපත්](references/official/)

## භාවිත කරන ආකාරය

```bash
git clone https://github.com/epunmanula/sri-lanka-pdpa-skill.git
cd sri-lanka-pdpa-skill
python3 scripts/validate_skill.py
python3 scripts/validate_sources.py
python3 scripts/privacy_audit.py /path/to/your-project
```

Coding agent එකේ support කරන skill installation ක්‍රමය අනුව repository folder එක සම්පූර්ණයෙන් import කරන්න. එසේ නැතිනම් project එකට access ලබාදී `SKILL.md` එක කියවා එහි workflow එක භාවිත කරන්න කියන්න.

උදාහරණ: "Use PrivacyGuard LK to review my student portal read-only and recommend privacy improvements."

Scanner එක source code බලන heuristic tool එකක්. එය live database access නොකරන අතර raw secrets report නොකරයි. Findings manually verify කරන්න. කිසිම code fix එකක් හෝ release එකක් legal compliance guarantee එකක් නොවේ.

[Developer guides](guides/) · [Checklists](checklists/) · [Templates](templates/) · [Full English README](README.md)
