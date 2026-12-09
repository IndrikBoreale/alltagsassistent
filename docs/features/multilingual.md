# English skill set (everyday-assistant)

All skills were German. Country-specific skills such as `brief-erklaeren` only make sense in Germany, while generic ones (meal plan, shopping list) work anywhere. The repository therefore carries a second, English skill set:

- German: `skills/`, guide `docs/anleitung/`, plugin `alltagsassistent` (`.claude-plugin/`).
- English: `en/skills/`, guide `en/docs/guide/`, plugin `everyday-assistant` (`en/.claude-plugin/`), adapted for US/UK rather than translated word for word. Skill heading `## Ground rules`.
- Both plugins are listed in `.claude-plugin/marketplace.json`, share one version and get their own release ZIPs (`alltagsassistent-*`, `everyday-assistant-*`).
- A generic skill exists in both sets; a country-specific one only in its country's language.

## Slices
Merge strictly in this order. A slice starts from `main` only after its predecessor is merged.

| # | Slice | Contains | Depends on | Branch |
|---|---|---|---|---|
| 1 | Infrastructure | checker, packager, release and CI config, English plugin entry, rules in CLAUDE.md and `new-skill`, this file (0 logic lines) | – | feat/en-skill-set-infra |
| 2 | English meal plan and shopping list | `en/skills/meal-plan`, `en/skills/shopping-list`, `en/docs/guide/`, `docs/skill-template.md`, English README section (~150 logic lines) | 1 | feat/en-meal-plan-shopping-list |
