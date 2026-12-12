# Evals: form-validation-ui

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: validate forms kindly.”

**Pass when:**
- Validate after the user leaves a field
- Show the message next to the field
- Keep what the user typed

## Scenario 2: repair
**Prompt:** “Here is the current state: Clear the form when one field is wrong. Improve it.”

**Pass when:**
- The result moves toward: Inline hint: use at least 8 characters
- Validate after the user leaves a field
- Show the message next to the field
- Keep what the user typed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Validate after the user leaves a field
- The agent says what it skipped and why
