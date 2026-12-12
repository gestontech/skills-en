# Evals: julia-lint

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: lint and format Julia.”

**Pass when:**
- Lint with JET and StaticLint
- Format with JuliaFormatter and never mix formatters
- Fail CI on lint and format errors

## Scenario 2: repair
**Prompt:** “Here is the current state: Style rules that live only in code review comments. Improve it.”

**Pass when:**
- The result moves toward: JET and StaticLint and JuliaFormatter enforced in CI
- Lint with JET and StaticLint
- Format with JuliaFormatter and never mix formatters
- Fail CI on lint and format errors

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Lint with JET and StaticLint
- The agent says what it skipped and why
