# Evals: sql-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common SQL security traps.”

**Pass when:**
- Use parameterized queries and least-privilege roles
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: SELECT * FROM users WHERE name = '" + name + "'. Improve it.”

**Pass when:**
- The result moves toward: SELECT id FROM users WHERE name = $1
- Use parameterized queries and least-privilege roles
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use parameterized queries and least-privilege roles
- The agent says what it skipped and why
