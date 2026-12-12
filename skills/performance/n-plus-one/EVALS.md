# Evals: n-plus-one

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid N plus one queries.”

**Pass when:**
- Spot one query per item inside a loop
- Fetch related data with a join or an include
- Batch lookups by id

## Scenario 2: repair
**Prompt:** “Here is the current state: Load 100 orders and run 100 customer queries. Improve it.”

**Pass when:**
- The result moves toward: Load orders with customers in one query
- Spot one query per item inside a loop
- Fetch related data with a join or an include
- Batch lookups by id

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Spot one query per item inside a loop
- The agent says what it skipped and why
