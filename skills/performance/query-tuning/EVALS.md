# Evals: query-tuning

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up database queries.”

**Pass when:**
- Read the query plan
- Index the columns used to filter and sort
- Avoid functions on indexed columns

## Scenario 2: repair
**Prompt:** “Here is the current state: WHERE LOWER(email) = ? with no index. Improve it.”

**Pass when:**
- The result moves toward: An index on email and a normalized stored value
- Read the query plan
- Index the columns used to filter and sort
- Avoid functions on indexed columns

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Read the query plan
- The agent says what it skipped and why
