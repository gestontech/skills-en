# Evals: typescript-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: lint typescript well.”

**Pass when:**
- any forbidden
- Imports consistent
- Lint in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Any used freely. Improve it.”

**Pass when:**
- The result moves toward: Unknown with narrowing
- any forbidden
- Imports consistent
- Lint in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use typescript-eslint
- The agent says what it skipped and why
