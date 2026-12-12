# Evals: simple-tdd

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test-driven development: write a failing test, make it pass, clean up.”

**Pass when:**
- Write one failing test for one rule
- Write the least code that makes it pass
- Refactor only while the tests are green

## Scenario 2: repair
**Prompt:** “Here is the current state: Write the whole function, then add tests that match it. Improve it.”

**Pass when:**
- The result moves toward: Red test, green test, cleanup, next test
- Write one failing test for one rule
- Write the least code that makes it pass
- Refactor only while the tests are green

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write one failing test for one rule
- The agent says what it skipped and why
