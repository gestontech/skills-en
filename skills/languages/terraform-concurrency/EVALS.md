# Evals: terraform-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid conflicting changes.”

**Pass when:**
- Locks work
- One apply at a time
- Pipelines serialized

## Scenario 2: repair
**Prompt:** “Here is the current state: Two engineers apply at once. Improve it.”

**Pass when:**
- The result moves toward: Locked pipeline
- Locks work
- One apply at a time
- Pipelines serialized

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Rely on state locking
- The agent says what it skipped and why
