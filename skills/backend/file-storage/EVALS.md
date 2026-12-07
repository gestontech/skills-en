# Evals: file-storage

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: store files properly.”

**Pass when:**
- Files not in the database
- Private files signed
- Old files expire

## Scenario 2: repair
**Prompt:** “Here is the current state: Store images as database blobs. Improve it.”

**Pass when:**
- The result moves toward: Object storage with signed links
- Files not in the database
- Private files signed
- Old files expire

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use object storage, not the database
- The agent says what it skipped and why
