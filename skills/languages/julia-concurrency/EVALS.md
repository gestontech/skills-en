# Evals: julia-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use julia parallelism.”

**Pass when:**
- No global mutation
- Locks used
- Results reproducible

## Scenario 2: repair
**Prompt:** “Here is the current state: Mutate a global from many threads. Improve it.”

**Pass when:**
- The result moves toward: Return values from tasks
- No global mutation
- Locks used
- Results reproducible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Threads.@spawn for tasks
- The agent says what it skipped and why
