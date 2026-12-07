# Evals: perl-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run work in parallel in perl.”

**Pass when:**
- Children reaped
- Failures reported
- State not shared

## Scenario 2: repair
**Prompt:** “Here is the current state: fork with no wait. Improve it.”

**Pass when:**
- The result moves toward: ForkManager
- Children reaped
- Failures reported
- State not shared

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Parallel::ForkManager for processes
- The agent says what it skipped and why
