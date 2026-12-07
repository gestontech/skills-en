# Evals: javascript-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: standardize javascript style.”

**Pass when:**
- Lint passes
- No var
- Format enforced

## Scenario 2: repair
**Prompt:** “Here is the current state: Mixed styles per file. Improve it.”

**Pass when:**
- The result moves toward: Automated format
- Lint passes
- No var
- Format enforced

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use ESLint and Prettier
- The agent says what it skipped and why
