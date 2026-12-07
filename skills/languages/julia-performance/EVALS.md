# Evals: julia-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make julia fast.”

**Pass when:**
- Type stability checked
- Allocations low
- Benchmarks exist

## Scenario 2: repair
**Prompt:** “Here is the current state: Untyped global in a hot loop. Improve it.”

**Pass when:**
- The result moves toward: Pass it as an argument
- Type stability checked
- Allocations low
- Benchmarks exist

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Avoid non-constant globals
- The agent says what it skipped and why
