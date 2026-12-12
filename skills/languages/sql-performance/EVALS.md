# Evals: sql-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up SQL code.”

**Pass when:**
- Profile with EXPLAIN ANALYZE before changing code
- Index the columns you filter and join on and select only needed columns
- Change one thing and measure again

## Scenario 2: repair
**Prompt:** “Here is the current state: Optimize the part that looks slow without measuring. Improve it.”

**Pass when:**
- The result moves toward: A profile from EXPLAIN ANALYZE and one measured change
- Profile with EXPLAIN ANALYZE before changing code
- Index the columns you filter and join on and select only needed columns
- Change one thing and measure again

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Profile with EXPLAIN ANALYZE before changing code
- The agent says what it skipped and why
