# Evals: bot-logging

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep a useful trace.”

**Pass when:**
- No sensitive data
- Logs readable
- Rotation active

## Scenario 2: repair
**Prompt:** “Here is the current state: Full number and message in clear. Improve it.”

**Pass when:**
- The result moves toward: Hashed id and request type
- No sensitive data
- Logs readable
- Rotation active

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Time, anonymized number, request type
- The agent says what it skipped and why
