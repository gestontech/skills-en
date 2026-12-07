# Evals: haskell-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use haskell concurrency well.”

**Pass when:**
- Shared state in STM
- Thread failures handled
- No deadlocks

## Scenario 2: repair
**Prompt:** “Here is the current state: forkIO with no error handling. Improve it.”

**Pass when:**
- The result moves toward: async with waiting
- Shared state in STM
- Thread failures handled
- No deadlocks

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use STM for shared state
- The agent says what it skipped and why
