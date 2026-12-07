# Evals: objc-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use grand central dispatch well.”

**Pass when:**
- Main thread free
- No sync on own queue
- State protected

## Scenario 2: repair
**Prompt:** “Here is the current state: dispatch_sync onto the current queue. Improve it.”

**Pass when:**
- The result moves toward: Async dispatch
- Main thread free
- No sync on own queue
- State protected

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never block the main queue
- The agent says what it skipped and why
