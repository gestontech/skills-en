# Evals: n-plus-one

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid n plus one queries.”

**Pass when:**
- Query count asserted
- No query in a loop
- Page loads in few queries

## Scenario 2: repair
**Prompt:** “Here is the current state: A query for each list item. Improve it.”

**Pass when:**
- The result moves toward: One query for all items
- Query count asserted
- No query in a loop
- Page loads in few queries

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Load related data in one query
- The agent says what it skipped and why
