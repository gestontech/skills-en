# Evals: ruby-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use concurrency in ruby.”

**Pass when:**
- Workers used
- State thread-safe
- CPU work isolated

## Scenario 2: repair
**Prompt:** “Here is the current state: Mutate globals from threads. Improve it.”

**Pass when:**
- The result moves toward: Immutable shared data
- Workers used
- State thread-safe
- CPU work isolated

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Know that threads help with I/O waits
- The agent says what it skipped and why
