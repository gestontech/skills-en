# Evals: disaster-recovery

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: recover from the worst day.”

**Pass when:**
- Goals written
- Restore tested
- Runbook current

## Scenario 2: repair
**Prompt:** “Here is the current state: Backups nobody has restored. Improve it.”

**Pass when:**
- The result moves toward: Quarterly restore drill
- Goals written
- Restore tested
- Runbook current

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define recovery time and data loss goals
- The agent says what it skipped and why
