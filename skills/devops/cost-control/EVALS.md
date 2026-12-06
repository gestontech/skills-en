# Evals: cost-control

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep cloud costs in check.”

**Pass when:**
- Alert at 80 percent
- Resources tagged
- Monthly review done

## Scenario 2: repair
**Prompt:** “Here is the current state: Surprise invoice. Improve it.”

**Pass when:**
- The result moves toward: Budget alert before overspend
- Alert at 80 percent
- Resources tagged
- Monthly review done

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Set budgets and alerts
- The agent says what it skipped and why
