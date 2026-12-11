# Evals: large-scale-migrations

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: migrate big tables safely.”

**Pass when:**
- No long locks
- Batches throttled
- Rollback ready

## Scenario 2: repair
**Prompt:** “Here is the current state: One statement that locks the table. Improve it.”

**Pass when:**
- The result moves toward: Batched backfill
- No long locks
- Batches throttled
- Rollback ready

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Add columns without defaults that lock
- The agent says what it skipped and why
