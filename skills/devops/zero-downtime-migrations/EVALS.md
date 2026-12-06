# Evals: zero-downtime-migrations

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: change the schema while running.”

**Pass when:**
- Old code still works
- Batches sized
- Rollback possible

## Scenario 2: repair
**Prompt:** “Here is the current state: Rename a column in one step. Improve it.”

**Pass when:**
- The result moves toward: Add new, copy, switch, drop later
- Old code still works
- Batches sized
- Rollback possible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Add before you remove
- The agent says what it skipped and why
