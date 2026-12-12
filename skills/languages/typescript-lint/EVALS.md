# Evals: typescript-lint

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: lint and format TypeScript.”

**Pass when:**
- Lint with typescript-eslint
- Format with Prettier and never mix formatters
- Fail CI on lint and format errors

## Scenario 2: repair
**Prompt:** “Here is the current state: Style rules that live only in code review comments. Improve it.”

**Pass when:**
- The result moves toward: typescript-eslint and Prettier enforced in CI
- Lint with typescript-eslint
- Format with Prettier and never mix formatters
- Fail CI on lint and format errors

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Lint with typescript-eslint
- The agent says what it skipped and why
