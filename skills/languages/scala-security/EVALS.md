# Evals: scala-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common Scala security traps.”

**Pass when:**
- Avoid unsafe deserialization and string-built queries
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: sql"SELECT * FROM t WHERE id=$id" unchecked. Improve it.”

**Pass when:**
- The result moves toward: a bound query parameter
- Avoid unsafe deserialization and string-built queries
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Avoid unsafe deserialization and string-built queries
- The agent says what it skipped and why
