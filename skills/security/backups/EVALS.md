# Evals: backups

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: back up for real.”

**Pass when:**
- Back up automatically and often
- Keep copies in another place
- Encrypt backups

## Scenario 2: repair
**Prompt:** “Here is the current state: A backup nobody has ever restored. Improve it.”

**Pass when:**
- The result moves toward: Nightly encrypted backup with a monthly restore test
- Back up automatically and often
- Keep copies in another place
- Encrypt backups

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Back up automatically and often
- The agent says what it skipped and why
