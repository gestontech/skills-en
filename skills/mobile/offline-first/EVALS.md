# Evals: offline-first

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: work without a network.”

**Pass when:**
- Store data locally first and sync later
- Queue changes made offline
- Show the sync state

## Scenario 2: repair
**Prompt:** “Here is the current state: A spinner forever when the network drops. Improve it.”

**Pass when:**
- The result moves toward: Edits saved locally and synced when back online
- Store data locally first and sync later
- Queue changes made offline
- Show the sync state

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Store data locally first and sync later
- The agent says what it skipped and why
