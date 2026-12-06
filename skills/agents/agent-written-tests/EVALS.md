# Evals: agent-written-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: have agents write useful tests.”

**Pass when:**
- Edge cases covered
- Independent tests
- Descriptive names

## Scenario 2: repair
**Prompt:** “Here is the current state: Test that repeats the function. Improve it.”

**Pass when:**
- The result moves toward: Test that checks the expected result
- Edge cases covered
- Independent tests
- Descriptive names

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One test per behavior
- The agent says what it skipped and why
