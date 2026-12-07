# Evals: pascal-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use threads safely.”

**Pass when:**
- UI updated on the main thread
- Locks used
- Main thread free

## Scenario 2: repair
**Prompt:** “Here is the current state: Touch controls from a worker thread. Improve it.”

**Pass when:**
- The result moves toward: Synchronize
- UI updated on the main thread
- Locks used
- Main thread free

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use TThread correctly
- The agent says what it skipped and why
