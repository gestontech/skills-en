# Evals: object-storage-policies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: lock down storage buckets.”

**Pass when:**
- No public bucket
- Versioning on
- Lifecycle set

## Scenario 2: repair
**Prompt:** “Here is the current state: Public bucket with private files. Improve it.”

**Pass when:**
- The result moves toward: Private bucket with signed links
- No public bucket
- Versioning on
- Lifecycle set

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Block public access by default
- The agent says what it skipped and why
