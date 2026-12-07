# Evals: vba-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test vba code.”

**Pass when:**
- Logic testable
- Samples stored
- Edge cases covered

## Scenario 2: repair
**Prompt:** “Here is the current state: Test only by clicking. Improve it.”

**Pass when:**
- The result moves toward: Rubberduck tests
- Logic testable
- Samples stored
- Edge cases covered

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Rubberduck unit tests
- The agent says what it skipped and why
