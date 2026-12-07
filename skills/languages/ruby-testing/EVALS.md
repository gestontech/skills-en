# Evals: ruby-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test ruby code.”

**Pass when:**
- Tests deterministic
- Factories small
- No sleeps

## Scenario 2: repair
**Prompt:** “Here is the current state: Fixtures with hundreds of records. Improve it.”

**Pass when:**
- The result moves toward: Small factories
- Tests deterministic
- Factories small
- No sleeps

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use RSpec or Minitest consistently
- The agent says what it skipped and why
