# Evals: solidity-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test smart contracts hard.”

**Pass when:**
- Fuzzing on
- Edge cases covered
- Reverts tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Only the happy path. Improve it.”

**Pass when:**
- The result moves toward: Fuzz and revert tests
- Fuzzing on
- Edge cases covered
- Reverts tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write unit tests for every function
- The agent says what it skipped and why
