# Evals: offline-sync-conflicts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: sync data without losing edits.”

**Pass when:**
- Track a version or timestamp for each record
- Choose a rule: last write wins or merge
- Show conflicts only when needed

## Scenario 2: repair
**Prompt:** “Here is the current state: Overwrite changes made on another device. Improve it.”

**Pass when:**
- The result moves toward: Merge by field with a version check
- Track a version or timestamp for each record
- Choose a rule: last write wins or merge
- Show conflicts only when needed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Track a version or timestamp for each record
- The agent says what it skipped and why
