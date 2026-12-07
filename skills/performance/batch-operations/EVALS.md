# Evals: batch-operations

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: do work in batches.”

**Pass when:**
- One statement for many rows
- Failures retried
- Progress visible

## Scenario 2: repair
**Prompt:** “Here is the current state: Insert rows one at a time. Improve it.”

**Pass when:**
- The result moves toward: Insert 500 rows per statement
- One statement for many rows
- Failures retried
- Progress visible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Batch inserts and updates
- The agent says what it skipped and why
