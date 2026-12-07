# Evals: form-validation-ui

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: validate forms kindly.”

**Pass when:**
- Errors specific
- Values preserved
- Double submit prevented

## Scenario 2: repair
**Prompt:** “Here is the current state: Clear the form when one field is wrong. Improve it.”

**Pass when:**
- The result moves toward: Keep input and highlight the field
- Errors specific
- Values preserved
- Double submit prevented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Validate on blur and submit
- The agent says what it skipped and why
