# Evals: end-to-end-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test full user journeys.”

**Pass when:**
- Cover only the key user journeys
- Use stable selectors
- Start from known test data

## Scenario 2: repair
**Prompt:** “Here is the current state: Hundreds of slow UI tests for every detail. Improve it.”

**Pass when:**
- The result moves toward: Five tests for sign-up, search and checkout
- Cover only the key user journeys
- Use stable selectors
- Start from known test data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Cover only the key user journeys
- The agent says what it skipped and why
