# Evals: file-storage

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: store files properly.”

**Pass when:**
- Store files in object storage, not the database
- Use random keys, never user filenames
- Serve private files with signed URLs

## Scenario 2: repair
**Prompt:** “Here is the current state: User uploads stored on the app server disk. Improve it.”

**Pass when:**
- The result moves toward: Bucket with signed URLs and expiry
- Store files in object storage, not the database
- Use random keys, never user filenames
- Serve private files with signed URLs

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Store files in object storage, not the database
- The agent says what it skipped and why
