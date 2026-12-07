# Evals: ocaml-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up ocaml.”

**Pass when:**
- Benchmarks stored
- Comparisons specialized
- Allocations watched

## Scenario 2: repair
**Prompt:** “Here is the current state: Polymorphic equality in a hot loop. Improve it.”

**Pass when:**
- The result moves toward: Typed comparison
- Benchmarks stored
- Comparisons specialized
- Allocations watched

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Profile with perf
- The agent says what it skipped and why
