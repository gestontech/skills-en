# Evals: pii-in-logs

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep personal data out of logs.”

**Pass when:**
- List which fields are personal data
- Mask or drop them before logging
- Log ids instead of emails

## Scenario 2: repair
**Prompt:** “Here is the current state: Log the full request body with email and card. Improve it.”

**Pass when:**
- The result moves toward: Log user id only, email masked
- List which fields are personal data
- Mask or drop them before logging
- Log ids instead of emails

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List which fields are personal data
- The agent says what it skipped and why
