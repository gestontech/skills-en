# Evals: cobol-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle batch concurrency.”

**Pass when:**
- Restart points exist
- Locks short
- Schedule documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Two jobs update one file. Improve it.”

**Pass when:**
- The result moves toward: Serialize or lock
- Restart points exist
- Locks short
- Schedule documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Schedule batch jobs explicitly
- The agent says what it skipped and why
