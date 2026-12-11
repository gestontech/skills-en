# Evals: accessible-forms

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: forms everyone can complete.”

**Pass when:**
- Labels programmatic
- Errors announced
- Required fields marked

## Scenario 2: repair
**Prompt:** “Here is the current state: Placeholder as the only label. Improve it.”

**Pass when:**
- The result moves toward: A label element
- Labels programmatic
- Errors announced
- Required fields marked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Visible labels tied to inputs
- The agent says what it skipped and why
