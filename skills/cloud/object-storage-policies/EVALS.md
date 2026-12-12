# Evals: object-storage-policies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: lock down storage buckets.”

**Pass when:**
- Block public access by default
- Grant access with narrow policies
- Turn on versioning and encryption

## Scenario 2: repair
**Prompt:** “Here is the current state: A public bucket with customer files. Improve it.”

**Pass when:**
- The result moves toward: Private bucket with signed URLs and encryption
- Block public access by default
- Grant access with narrow policies
- Turn on versioning and encryption

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Block public access by default
- The agent says what it skipped and why
