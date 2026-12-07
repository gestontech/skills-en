# Evals: terraform-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prevent bad configurations.”

**Pass when:**
- Inputs validated
- Conditions defined
- Messages clear

## Scenario 2: repair
**Prompt:** “Here is the current state: Accept any string for a region. Improve it.”

**Pass when:**
- The result moves toward: Validation block
- Inputs validated
- Conditions defined
- Messages clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use variable validation blocks
- The agent says what it skipped and why
