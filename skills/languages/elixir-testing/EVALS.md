# Evals: elixir-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test elixir code.”

**Pass when:**
- Tests async where safe
- Mocks via behaviours
- Fast suite

## Scenario 2: repair
**Prompt:** “Here is the current state: Global mocks. Improve it.”

**Pass when:**
- The result moves toward: Behaviour-based mocks
- Tests async where safe
- Mocks via behaviours
- Fast suite

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use ExUnit
- The agent says what it skipped and why
