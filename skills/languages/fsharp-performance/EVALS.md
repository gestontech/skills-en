# Evals: fsharp-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up f#.”

**Pass when:**
- Benchmarks exist
- Allocations measured
- Right collection

## Scenario 2: repair
**Prompt:** “Here is the current state: Long lazy sequences in tight loops. Improve it.”

**Pass when:**
- The result moves toward: Arrays
- Benchmarks exist
- Allocations measured
- Right collection

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Benchmark with BenchmarkDotNet
- The agent says what it skipped and why
