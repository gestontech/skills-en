# Evals: privacy-compliance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: respect privacy.”

**Pass when:**
- Policy online
- Deletion possible
- Consent recorded

## Scenario 2: repair
**Prompt:** “Here is the current state: Collect birth date for no reason. Improve it.”

**Pass when:**
- The result moves toward: Collect only the email
- Policy online
- Deletion possible
- Consent recorded

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Collect the minimum
- The agent says what it skipped and why
