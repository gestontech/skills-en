# Agent instructions

Mission: keep this skills repository clear, short and verified.

## Commands
- Validate: `python3 scripts/validate.py`
- Rebuild catalog: `python3 scripts/build_catalog.py`
- New skill: `python3 scripts/new_skill.py <category> <name> "<description>"`

## Rules
- One skill is one folder `skills/<category>/<name>/` with `SKILL.md`.
- Frontmatter `name` equals the folder name.
- Description says when to use the skill, 300 characters at most.
- A `SKILL.md` has at most 60 lines.
- Reference skills also need `CHECKLIST.md`, `EXAMPLE.md`, `EVALS.md`.
- Write plain English in short sentences.
