# Evals: rust-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use rust concurrency safely.”

**Pass when:**
- No blocking in async
- Locks short
- Cancellation handled

## Scenario 2: repair
**Prompt:** “Here is the current state: std sleep in async code. Improve it.”

**Pass when:**
- The result moves toward: tokio sleep
- No blocking in async
- Locks short
- Cancellation handled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Send and Sync bounds
- The agent says what it skipped and why
