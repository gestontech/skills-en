# Evals: managed-databases

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run databases without pain.”

**Pass when:**
- Backups verified
- Alerts set
- Failover tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Database on a single server with no backup. Improve it.”

**Pass when:**
- The result moves toward: Managed instance with backups
- Backups verified
- Alerts set
- Failover tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Enable automated backups
- The agent says what it skipped and why
