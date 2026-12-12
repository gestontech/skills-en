# Evals: java-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common Java security traps.”

**Pass when:**
- Never deserialize untrusted data and use prepared statements
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: "SELECT * FROM t WHERE id=" + id. Improve it.”

**Pass when:**
- The result moves toward: PreparedStatement with a bound parameter
- Never deserialize untrusted data and use prepared statements
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never deserialize untrusted data and use prepared statements
- The agent says what it skipped and why
