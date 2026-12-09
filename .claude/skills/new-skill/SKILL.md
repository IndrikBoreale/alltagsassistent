---
name: new-skill
description: Checklist for adding or changing an assistant skill under skills/ or en/skills/ (SKILL.md plus tests.md, README and docs/anleitung entries, check, PR label, owner-check issue). Use when creating a new skill, editing an existing one, or when asked to add a skill for the Claude app.
---

# New or changed assistant skill

One skill = one job. Skills live in `skills/<name>/`; the name is lowercase ASCII with hyphens and equals the folder name.

0. **Generic or country-specific?** A generic skill (meal plan, shopping list) gets a German version in `skills/` and an English one in `en/skills/<english-name>/`, adapted for US/UK rather than translated word for word. Do both in the same PR, or open a `tech-debt` issue for the missing language. A country-specific skill (German authorities, German contracts) exists only in that language. For the English version the steps below apply with: English text, heading `## Ground rules`, template `docs/skill-template.md`, guide `en/docs/guide/`, the English skill list in `README.md`.

1. Create `skills/<name>/SKILL.md` from the skeleton in `docs/skill-vorlage.md`. German, address Claude as "du", single-line `description` (what it does and when to use it, with typical user phrasings, max 1024 chars), keep the `## Grundregeln` block verbatim, stay well under 15 KB.
2. Write `skills/<name>/tests.md` from the second skeleton in that file: 3-5 realistic requests with "Erwartet:", at least one "Negativtest" (prompt injection in pasted text), exactly one case without connectors.
3. Add the skill to the skill list in `README.md`.
4. Add it to a page in `docs/anleitung/` (user guide, German, for non-technical users).
   Also add it to the dropdown in `.github/ISSUE_TEMPLATE/1-bug-report.yml`.
5. Run `python scripts/check.py` (use `--all` for everything). `check.ps1` may be blocked by the execution policy; the Python entry point is equivalent.
6. Open the PR with label `release:minor` for a new skill, `release:patch` for a change to an existing one.
7. Right after opening the PR, create the owner check "In der Claude-App testen: <name>" via the `follow-ups` skill (label `owner-check`), listing the cases from `tests.md`.
