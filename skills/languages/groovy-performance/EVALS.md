# Evals: groovy-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up groovy.”

**Pass when:**
- Hot paths static
- Profile reviewed
- Allocations low

## Scenario 2: repair
**Prompt:** “Here is the current state: Dynamic calls in a tight loop. Improve it.”

**Pass when:**
- The result moves toward: Static compile
- Hot paths static
- Profile reviewed
- Allocations low

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use CompileStatic on hot paths
- The agent says what it skipped and why
