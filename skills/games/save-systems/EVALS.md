# Evals: save-systems

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: save progress safely.”

**Pass when:**
- Version the save format
- Write to a temporary file, then swap
- Keep a backup of the last good save

## Scenario 2: repair
**Prompt:** “Here is the current state: Overwrite the save file in place. Improve it.”

**Pass when:**
- The result moves toward: Write, verify, then replace and keep a backup
- Version the save format
- Write to a temporary file, then swap
- Keep a backup of the last good save

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Version the save format
- The agent says what it skipped and why
