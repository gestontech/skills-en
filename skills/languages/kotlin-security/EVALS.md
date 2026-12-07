# Evals: kotlin-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid kotlin app security traps.”

**Pass when:**
- Keystore used
- Input validated
- No sensitive logs

## Scenario 2: repair
**Prompt:** “Here is the current state: Token in plain preferences. Improve it.”

**Pass when:**
- The result moves toward: Keystore-backed storage
- Keystore used
- Input validated
- No sensitive logs

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Store secrets in the platform keystore
- The agent says what it skipped and why
