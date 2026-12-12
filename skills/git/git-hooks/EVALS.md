# Evals: git-hooks

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: automate checks before commit.”

**Pass when:**
- Keep hooks fast
- Run format and lint before commit
- Run tests before push or in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: A hook that takes five minutes and gets skipped. Improve it.”

**Pass when:**
- The result moves toward: A pre-commit hook that formats staged files
- Keep hooks fast
- Run format and lint before commit
- Run tests before push or in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep hooks fast
- The agent says what it skipped and why
