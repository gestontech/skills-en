# Evals: terraform-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test infrastructure code.”

**Pass when:**
- Plan reviewed
- Validate in CI
- Modules exemplified

## Scenario 2: repair
**Prompt:** “Here is the current state: Apply straight from a laptop. Improve it.”

**Pass when:**
- The result moves toward: Plan in CI
- Plan reviewed
- Validate in CI
- Modules exemplified

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run validate and plan in CI
- The agent says what it skipped and why
