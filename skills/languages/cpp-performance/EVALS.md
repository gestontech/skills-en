# Evals: cpp-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up c++.”

**Pass when:**
- Benchmarks exist
- Copies avoided
- Hot spots identified

## Scenario 2: repair
**Prompt:** “Here is the current state: Copy big objects in loops. Improve it.”

**Pass when:**
- The result moves toward: Move or reference
- Benchmarks exist
- Copies avoided
- Hot spots identified

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Profile with perf or a profiler
- The agent says what it skipped and why
