# Evals: encryption-at-rest

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: encrypt stored data.”

**Pass when:**
- Encryption on
- Key access limited
- Rotation scheduled

## Scenario 2: repair
**Prompt:** “Here is the current state: Plain text sensitive data. Improve it.”

**Pass when:**
- The result moves toward: Encrypted fields with managed keys
- Encryption on
- Key access limited
- Rotation scheduled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use managed encryption for disks and databases
- The agent says what it skipped and why
