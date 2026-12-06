# Evals: forms

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: design forms people finish.”

**Pass when:**
- Ask for the minimum
- Error is understandable
- Button is explicit

## Scenario 2: repair
**Prompt:** “Here is the current state: Button “Submit” and error “Invalid”. Improve it.”

**Pass when:**
- The result moves toward: Button “Create my account” and “Enter a valid email”
- Ask for the minimum
- Error is understandable
- Button is explicit

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One field per row
- The agent says what it skipped and why
