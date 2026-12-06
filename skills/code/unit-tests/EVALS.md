# Evals: unit-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: reliable tests.”

**Pass when:**
- Fast tests
- Isolated tests
- Edge cases present

## Scenario 2: repair
**Prompt:** “Here is the current state: Test calling a real service. Improve it.”

**Pass when:**
- The result moves toward: Mocked service
- Fast tests
- Isolated tests
- Edge cases present

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One behavior per test
- The agent says what it skipped and why
