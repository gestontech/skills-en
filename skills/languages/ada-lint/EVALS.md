# Evals: ada-lint

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: lint and format Ada.”

**Pass when:**
- Lint with GNATcheck and compiler warnings
- Format with gnatpp and never mix formatters
- Fail CI on lint and format errors

## Scenario 2: repair
**Prompt:** “Here is the current state: Style rules that live only in code review comments. Improve it.”

**Pass when:**
- The result moves toward: GNATcheck and compiler warnings and gnatpp enforced in CI
- Lint with GNATcheck and compiler warnings
- Format with gnatpp and never mix formatters
- Fail CI on lint and format errors

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Lint with GNATcheck and compiler warnings
- The agent says what it skipped and why
