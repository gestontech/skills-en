# Evals: batch-operations

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: do work in batches.”

**Pass when:**
- Group many small operations into one
- Choose a batch size you can measure
- Handle partial failures

## Scenario 2: repair
**Prompt:** “Here is the current state: One database call per row for 10,000 rows. Improve it.”

**Pass when:**
- The result moves toward: One insert of 500 rows at a time
- Group many small operations into one
- Choose a batch size you can measure
- Handle partial failures

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Group many small operations into one
- The agent says what it skipped and why
