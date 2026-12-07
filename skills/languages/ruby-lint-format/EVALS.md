# Evals: ruby-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep ruby consistent.”

**Pass when:**
- RuboCop passes
- Config committed
- Autocorrect reviewed

## Scenario 2: repair
**Prompt:** “Here is the current state: Style changes in every pull request. Improve it.”

**Pass when:**
- The result moves toward: One RuboCop config
- RuboCop passes
- Config committed
- Autocorrect reviewed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use RuboCop
- The agent says what it skipped and why
