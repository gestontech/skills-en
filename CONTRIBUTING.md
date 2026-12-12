# Contributing

New skills and fixes are welcome. Keep each pull request to one skill.

## Add a skill

1. Create the folder from the scaffolder:

   ```bash
   python3 scripts/new_skill.py <category> <name> "<description>"
   ```

2. Fill the four files:
   - `SKILL.md`: front matter, a short "When to use" and four to six numbered rules, in under 60 lines.
   - `CHECKLIST.md`: what to tick before calling the work done.
   - `EXAMPLE.md`: a bad and a good example side by side.
   - `EVALS.md`: three scenarios with measurable pass criteria.
3. Add the skill to the table in `skills/<category>/README.md` and update the counts in `README.md` (the category card, the badge and the stats image). The validator checks them.
4. Run the checks and commit the regenerated catalog:

   ```bash
   python3 scripts/validate.py
   python3 scripts/build_catalog.py
   ```

## Rules

- The skill name is lowercase, with hyphens, and matches its folder.
- Quote the `description` in the front matter. It contains `: ` and plain YAML would fail.
- Write original text. Do not copy from other projects.
- Prefer rules an agent can check over general advice.
- Keep examples small and realistic.

## Fixes

Open an issue first for large changes. For typos and small corrections, a pull request is enough.
