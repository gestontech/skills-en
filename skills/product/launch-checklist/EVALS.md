# Evals: launch-checklist

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: launch without surprises.”

**Pass when:**
- Fresh install tested
- Alerts working
- Rollback rehearsed

## Scenario 2: repair
**Prompt:** “Here is the current state: Launch on Friday night. Improve it.”

**Pass when:**
- The result moves toward: Launch on Tuesday morning
- Fresh install tested
- Alerts working
- Rollback rehearsed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Test install from scratch
- The agent says what it skipped and why
