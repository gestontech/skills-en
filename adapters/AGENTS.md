# Agent instructions

This project uses skills. Each skill is a folder in `skills/<category>/<name>/` with `SKILL.md`, `CHECKLIST.md`, `EXAMPLE.md` and `EVALS.md`.

## How to work

1. If you are unsure which skill applies, run `which-skill` first.
2. For a new idea, run `interview-me`, then `write-the-spec`, then `split-into-steps`.
3. Build one step at a time with `build-in-slices`. Verify each step before the next.
4. Before approving a change, run `two-axis-review`.
5. Read the matching `SKILL.md` before you touch an area, such as security, testing or a programming language.

## Rules

- Follow the rules in the skill. Say so when you cannot.
- Tick the skill checklist before you call the work done.
- Say what you skipped and why.
- Never commit secrets.
