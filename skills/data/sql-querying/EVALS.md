# Evals: sql-querying

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write clear sql.”

**Pass when:**
- No select star in production
- Query under 1 second
- Indexes used

## Scenario 2: repair
**Prompt:** “Here is the current state: Select star with five nested subqueries. Improve it.”

**Pass when:**
- The result moves toward: Readable steps with named parts
- No select star in production
- Query under 1 second
- Indexes used

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Name columns explicitly
- The agent says what it skipped and why
