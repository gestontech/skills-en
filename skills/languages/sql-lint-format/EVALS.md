# Evals: sql-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep sql readable.”

**Pass when:**
- Format enforced
- Names explicit
- Queries readable

## Scenario 2: repair
**Prompt:** “Here is the current state: Single-line 80-clause queries. Improve it.”

**Pass when:**
- The result moves toward: Formatted CTEs
- Format enforced
- Names explicit
- Queries readable

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use sqlfluff or a formatter
- The agent says what it skipped and why
