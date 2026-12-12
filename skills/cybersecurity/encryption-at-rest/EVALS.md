# Evals: encryption-at-rest

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: encrypt stored data.”

**Pass when:**
- Encrypt databases, disks and backups
- Use managed keys or a key service
- Separate keys from the data

## Scenario 2: repair
**Prompt:** “Here is the current state: Customer data in plain text on disk. Improve it.”

**Pass when:**
- The result moves toward: Encrypted volume and database with a managed key
- Encrypt databases, disks and backups
- Use managed keys or a key service
- Separate keys from the data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Encrypt databases, disks and backups
- The agent says what it skipped and why
