# Evals: error-boundaries

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: contain failures.”

**Pass when:**
- One failure never blanks the app
- Fallback tested
- Error reported

## Scenario 2: repair
**Prompt:** “Here is the current state: White screen on one bad widget. Improve it.”

**Pass when:**
- The result moves toward: Fallback card with retry
- One failure never blanks the app
- Fallback tested
- Error reported

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Catch errors at module borders
- The agent says what it skipped and why
