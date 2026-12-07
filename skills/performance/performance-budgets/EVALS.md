# Evals: performance-budgets

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep speed from slipping.”

**Pass when:**
- Budget in CI
- Regressions blocked
- Numbers tracked

## Scenario 2: repair
**Prompt:** “Here is the current state: Notice slowness after launch. Improve it.”

**Pass when:**
- The result moves toward: Build fails when the page grows by 10 percent
- Budget in CI
- Regressions blocked
- Numbers tracked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Set limits for size and timing
- The agent says what it skipped and why
