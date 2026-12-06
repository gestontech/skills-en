# Evals: onboarding-flow

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: first steps without friction.”

**Pass when:**
- Usable within 10 seconds
- Skip works
- No form at the start

## Scenario 2: repair
**Prompt:** “Here is the current state: Ten explanation screens. Improve it.”

**Pass when:**
- The result moves toward: Three screens and a skip button
- Usable within 10 seconds
- Skip works
- No form at the start

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Three screens at most
- The agent says what it skipped and why
