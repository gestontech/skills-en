# Evals: performance-budgets

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep speed from slipping.”

**Pass when:**
- Set limits for page weight and load time
- Check them in CI
- Fail the build when a limit is passed

## Scenario 2: repair
**Prompt:** “Here is the current state: Speed that slowly gets worse with each release. Improve it.”

**Pass when:**
- The result moves toward: CI fails when the bundle exceeds 200 KB
- Set limits for page weight and load time
- Check them in CI
- Fail the build when a limit is passed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Set limits for page weight and load time
- The agent says what it skipped and why
