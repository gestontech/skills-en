# Evals: embedded-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test firmware.”

**Pass when:**
- Logic tested off-device
- Fault cases covered
- CI runs them

## Scenario 2: repair
**Prompt:** “Here is the current state: Test only on a desk by hand. Improve it.”

**Pass when:**
- The result moves toward: Automated tests
- Logic tested off-device
- Fault cases covered
- CI runs them

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Unit test logic on a computer
- The agent says what it skipped and why
