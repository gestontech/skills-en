# Evals: r-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: parallelize r work.”

**Pass when:**
- Workers limited
- Seeds set
- Results identical across runs

## Scenario 2: repair
**Prompt:** “Here is the current state: Parallelize with no seed control. Improve it.”

**Pass when:**
- The result moves toward: Set a parallel-safe seed
- Workers limited
- Seeds set
- Results identical across runs

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use future or parallel
- The agent says what it skipped and why
