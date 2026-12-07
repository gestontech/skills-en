# Evals: dart-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test dart and flutter code.”

**Pass when:**
- Widget tests present
- Dependencies fakeable
- Tests deterministic

## Scenario 2: repair
**Prompt:** “Here is the current state: Only manual testing on a device. Improve it.”

**Pass when:**
- The result moves toward: Widget tests
- Widget tests present
- Dependencies fakeable
- Tests deterministic

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use flutter_test or the test package
- The agent says what it skipped and why
