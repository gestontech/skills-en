# Evals: rust-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up rust.”

**Pass when:**
- Release builds measured
- Clones justified
- Benchmarks stored

## Scenario 2: repair
**Prompt:** “Here is the current state: Measure debug builds. Improve it.”

**Pass when:**
- The result moves toward: Measure release builds
- Release builds measured
- Clones justified
- Benchmarks stored

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Build with the release profile when measuring
- The agent says what it skipped and why
