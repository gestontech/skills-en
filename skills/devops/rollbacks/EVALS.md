# Evals: rollbacks

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: undo a bad release fast.”

**Pass when:**
- Keep the previous version ready
- Make rollback one command
- Practice it before you need it

## Scenario 2: repair
**Prompt:** “Here is the current state: Debug a broken release live for two hours. Improve it.”

**Pass when:**
- The result moves toward: One command returns to the last good version
- Keep the previous version ready
- Make rollback one command
- Practice it before you need it

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep the previous version ready
- The agent says what it skipped and why
