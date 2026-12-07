# Evals: offline-sync-conflicts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: sync data without losing edits.”

**Pass when:**
- Rule documented
- Edits never lost
- Sync visible

## Scenario 2: repair
**Prompt:** “Here is the current state: Last write silently wins. Improve it.”

**Pass when:**
- The result moves toward: Merge or ask the user
- Rule documented
- Edits never lost
- Sync visible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Queue changes locally
- The agent says what it skipped and why
