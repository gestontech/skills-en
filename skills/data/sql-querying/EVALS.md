# Evals: sql-querying

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write clear SQL.”

**Pass when:**
- Select only the columns you need
- Join on indexed keys
- Use clear aliases and formatting

## Scenario 2: repair
**Prompt:** “Here is the current state: SELECT star on a table with 50 million rows. Improve it.”

**Pass when:**
- The result moves toward: SELECT id, total FROM orders WHERE created_at >= ?
- Select only the columns you need
- Join on indexed keys
- Use clear aliases and formatting

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Select only the columns you need
- The agent says what it skipped and why
