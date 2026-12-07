# Evals: r-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test r code.”

**Pass when:**
- Tests exist
- Edge cases covered
- Fixtures small

## Scenario 2: repair
**Prompt:** “Here is the current state: Eyeball the printed output. Improve it.”

**Pass when:**
- The result moves toward: expect_equal
- Tests exist
- Edge cases covered
- Fixtures small

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use testthat
- The agent says what it skipped and why
