# Evals: fortran-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use fortran parallelism.”

**Pass when:**
- Results match serial runs
- Races checked
- Scaling measured

## Scenario 2: repair
**Prompt:** “Here is the current state: Update a shared array from many threads. Improve it.”

**Pass when:**
- The result moves toward: Reduction clause
- Results match serial runs
- Races checked
- Scaling measured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use OpenMP for shared memory
- The agent says what it skipped and why
