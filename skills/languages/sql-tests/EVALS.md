# Evals: sql-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test SQL code.”

**Pass when:**
- Use pgTAP or tests against a disposable database as the standard test runner
- Name tests after behavior and keep them independent
- Run the whole suite in CI on every change

## Scenario 2: repair
**Prompt:** “Here is the current state: Manual testing before each release. Improve it.”

**Pass when:**
- The result moves toward: A pgTAP or tests against a disposable database suite that runs in CI
- Use pgTAP or tests against a disposable database as the standard test runner
- Name tests after behavior and keep them independent
- Run the whole suite in CI on every change

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use pgTAP or tests against a disposable database as the standard test runner
- The agent says what it skipped and why
