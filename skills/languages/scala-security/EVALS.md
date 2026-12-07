# Evals: scala-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid scala security traps.”

**Pass when:**
- No untrusted deserialization
- Input parsed
- Queries parameterized

## Scenario 2: repair
**Prompt:** “Here is the current state: Deserialize a user-supplied object. Improve it.”

**Pass when:**
- The result moves toward: Decode into a case class
- No untrusted deserialization
- Input parsed
- Queries parameterized

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Avoid Java native serialization of untrusted data
- The agent says what it skipped and why
