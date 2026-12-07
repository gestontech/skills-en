# Evals: racket-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up racket.”

**Pass when:**
- Profile reviewed
- Hot paths efficient
- Contracts at boundaries

## Scenario 2: repair
**Prompt:** “Here is the current state: Contract checks in inner loops. Improve it.”

**Pass when:**
- The result moves toward: Contracts at module edges
- Profile reviewed
- Hot paths efficient
- Contracts at boundaries

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Profile with the profiler library
- The agent says what it skipped and why
