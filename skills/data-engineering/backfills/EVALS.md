# Evals: backfills

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: reprocess history safely.”

**Pass when:**
- Run backfills in small, restartable chunks
- Make each chunk idempotent
- Throttle to protect production

## Scenario 2: repair
**Prompt:** “Here is the current state: Rerun a year of data in one transaction. Improve it.”

**Pass when:**
- The result moves toward: Day-by-day chunks with a row count check
- Run backfills in small, restartable chunks
- Make each chunk idempotent
- Throttle to protect production

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run backfills in small, restartable chunks
- The agent says what it skipped and why
