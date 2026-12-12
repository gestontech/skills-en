# Evals: unit-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: reliable tests.”

**Pass when:**
- Test behavior, not implementation
- Keep each test independent and fast
- Name tests after the rule

## Scenario 2: repair
**Prompt:** “Here is the current state: Tests that depend on each other and the clock. Improve it.”

**Pass when:**
- The result moves toward: calculateTotal returns zero for an empty cart
- Test behavior, not implementation
- Keep each test independent and fast
- Name tests after the rule

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Test behavior, not implementation
- The agent says what it skipped and why
