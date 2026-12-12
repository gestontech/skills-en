# Evals: forms

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: design forms people finish.”

**Pass when:**
- Ask only for what you need
- Put labels above fields
- Validate when the field loses focus and explain the fix

## Scenario 2: repair
**Prompt:** “Here is the current state: Fifteen fields and errors shown only at the top. Improve it.”

**Pass when:**
- The result moves toward: Four fields, inline hints, one clear submit button
- Ask only for what you need
- Put labels above fields
- Validate when the field loses focus and explain the fix

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask only for what you need
- The agent says what it skipped and why
