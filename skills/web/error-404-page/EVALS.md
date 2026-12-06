# Evals: error-404-page

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a useful error page.”

**Pass when:**
- Tested with a missing address
- Home link works
- Tone is consistent

## Scenario 2: repair
**Prompt:** “Here is the current state: “Error”. Improve it.”

**Pass when:**
- The result moves toward: “This page does not exist. Go back home”
- Tested with a missing address
- Home link works
- Tone is consistent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Simple, human message
- The agent says what it skipped and why
