# Evals: bash-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run tasks in parallel safely.”

**Pass when:**
- Jobs awaited
- Lock used
- Failures reported

## Scenario 2: repair
**Prompt:** “Here is the current state: Background jobs left running. Improve it.”

**Pass when:**
- The result moves toward: wait and check codes
- Jobs awaited
- Lock used
- Failures reported

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use xargs -P or GNU parallel
- The agent says what it skipped and why
