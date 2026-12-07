# Evals: lua-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use coroutines well.”

**Pass when:**
- Main loop responsive
- Errors propagated
- State not shared unsafely

## Scenario 2: repair
**Prompt:** “Here is the current state: Long loop with no yield. Improve it.”

**Pass when:**
- The result moves toward: Yield between batches
- Main loop responsive
- Errors propagated
- State not shared unsafely

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use coroutines for cooperative tasks
- The agent says what it skipped and why
