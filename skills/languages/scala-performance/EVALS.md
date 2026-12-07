# Evals: scala-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up scala.”

**Pass when:**
- JMH benchmarks exist
- Recursion safe
- Allocations measured

## Scenario 2: repair
**Prompt:** “Here is the current state: Optimize without benchmarks. Improve it.”

**Pass when:**
- The result moves toward: JMH first
- JMH benchmarks exist
- Recursion safe
- Allocations measured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Benchmark with JMH
- The agent says what it skipped and why
