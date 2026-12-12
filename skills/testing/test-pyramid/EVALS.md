# Evals: test-pyramid

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: balance your test types.”

**Pass when:**
- Write many fast unit tests
- Add fewer integration tests
- Keep end-to-end tests to the key journeys

## Scenario 2: repair
**Prompt:** “Here is the current state: Almost all tests are slow browser tests. Improve it.”

**Pass when:**
- The result moves toward: Hundreds of unit, dozens of integration, few end-to-end
- Write many fast unit tests
- Add fewer integration tests
- Keep end-to-end tests to the key journeys

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write many fast unit tests
- The agent says what it skipped and why
