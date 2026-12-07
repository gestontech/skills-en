# Evals: end-to-end-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test full user journeys.”

**Pass when:**
- Critical journeys covered
- No sleeps
- Failures include screenshots

## Scenario 2: repair
**Prompt:** “Here is the current state: End-to-end test for every button. Improve it.”

**Pass when:**
- The result moves toward: Five journeys that earn money
- Critical journeys covered
- No sleeps
- Failures include screenshots

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Cover only the 3 to 5 critical journeys
- The agent says what it skipped and why
