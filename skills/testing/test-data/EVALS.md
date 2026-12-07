# Evals: test-data

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage test data.”

**Pass when:**
- No shared mutable fixtures
- No real personal data
- Data readable in the test

## Scenario 2: repair
**Prompt:** “Here is the current state: One giant shared fixture file. Improve it.”

**Pass when:**
- The result moves toward: A factory with sensible defaults
- No shared mutable fixtures
- No real personal data
- Data readable in the test

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Build data with small factories
- The agent says what it skipped and why
