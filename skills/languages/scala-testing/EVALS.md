# Evals: scala-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test scala code.”

**Pass when:**
- Pure logic property-tested
- Effects isolated
- No sleeps

## Scenario 2: repair
**Prompt:** “Here is the current state: Test through a running server only. Improve it.”

**Pass when:**
- The result moves toward: Test pure functions directly
- Pure logic property-tested
- Effects isolated
- No sleeps

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use MUnit or ScalaTest
- The agent says what it skipped and why
