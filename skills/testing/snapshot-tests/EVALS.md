# Evals: snapshot-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use snapshots carefully.”

**Pass when:**
- Snapshot small, stable outputs
- Review every snapshot change
- Avoid snapshots of whole pages

## Scenario 2: repair
**Prompt:** “Here is the current state: Approve snapshot updates without looking. Improve it.”

**Pass when:**
- The result moves toward: A small snapshot of one component state
- Snapshot small, stable outputs
- Review every snapshot change
- Avoid snapshots of whole pages

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Snapshot small, stable outputs
- The agent says what it skipped and why
