# Evals: go-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep go code consistent.”

**Pass when:**
- Format enforced
- Vet clean
- Linter configured

## Scenario 2: repair
**Prompt:** “Here is the current state: Manual formatting. Improve it.”

**Pass when:**
- The result moves toward: gofmt on save
- Format enforced
- Vet clean
- Linter configured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run gofmt or goimports
- The agent says what it skipped and why
