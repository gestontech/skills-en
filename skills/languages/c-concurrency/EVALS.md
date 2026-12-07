# Evals: c-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use threads carefully in c.”

**Pass when:**
- No data races
- Lock order documented
- TSan clean

## Scenario 2: repair
**Prompt:** “Here is the current state: Global counters updated from many threads. Improve it.”

**Pass when:**
- The result moves toward: Mutex or atomics
- No data races
- Lock order documented
- TSan clean

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Minimize shared mutable state
- The agent says what it skipped and why
