---
name: new-feature
description: Step-by-step checklist for adding a new feature end to end (spec, models, storage, logic, errors, API, UI, texts, tests). Use when creating a new feature package, a new API route, a new page or tab, or a new database table or column.
---

# Adding a feature

<!-- TEMPLATE: replace each step with your project's real paths and one template file to copy.
     Point at an existing, clean example ("template: src/components/SeriesCard.tsx") instead of
     describing patterns in prose: Claude copies a good example more reliably than it follows rules. -->

Paths follow the naming convention in the root `CLAUDE.md` ("Where code lives").

1. **Spec:** write `docs/features/<area>.md`. Work that needs several PRs: use the `multi-pr` skill first. Add the feature to the README "Features" list in the PR that makes it usable.
2. **Models:** <where data types live>.
3. **Storage:** new tables or columns are a new timestamped migration `<migrations folder>/YYYYMMDDHHMM_<name>` (current UTC time). Never edit, rename or delete an existing migration.
4. **Logic:** <service module>. Calls to external services only through <the shared client>, so tests can swap in a fake.
5. **Errors:** raise <error helper> with a dotted code (`<area>.<reason>`); add its user text in <texts file>.
6. **API:** <router file>. It is registered automatically; do not edit <central app file>.
7. **Frontend calls:** <feature API file> (template: `<example file>`).
8. **UI:** <component folder> (template: `<example component>`). A new page/tab registers itself by <export convention>; never edit <central routing file>.
9. **Texts:** every new key in every language file.
10. **Tests:** `<tests>/test_<feature>` with the shared fixtures and a fake for external services.
11. **Module map:** only if the feature breaks the naming convention, add a row to the table in the root `CLAUDE.md`. Then run `scripts/check`.
