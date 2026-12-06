# Evals: backups

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: back up for real.”

**Pass when:**
- Restore tested
- External copy
- Rotation active

## Scenario 2: repair
**Prompt:** “Here is the current state: Backup never tested. Improve it.”

**Pass when:**
- The result moves toward: Successful restore this month
- Restore tested
- External copy
- Rotation active

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Automatic daily backup
- The agent says what it skipped and why
