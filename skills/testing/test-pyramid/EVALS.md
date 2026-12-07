# Evals: test-pyramid

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: balance your test types.”

**Pass when:**
- Most tests run in milliseconds
- Slow tests are few
- Suite time tracked

## Scenario 2: repair
**Prompt:** “Here is the current state: Only slow browser tests. Improve it.”

**Pass when:**
- The result moves toward: Mostly unit tests, a few journeys
- Most tests run in milliseconds
- Slow tests are few
- Suite time tracked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Many fast unit tests
- The agent says what it skipped and why
