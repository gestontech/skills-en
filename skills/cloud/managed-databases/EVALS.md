# Evals: managed-databases

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run databases without pain.”

**Pass when:**
- Use automated backups and point-in-time recovery
- Run in multiple zones for important data
- Monitor connections and storage

## Scenario 2: repair
**Prompt:** “Here is the current state: A self-managed database on a single VM. Improve it.”

**Pass when:**
- The result moves toward: Managed database with backups and a standby
- Use automated backups and point-in-time recovery
- Run in multiple zones for important data
- Monitor connections and storage

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use automated backups and point-in-time recovery
- The agent says what it skipped and why
