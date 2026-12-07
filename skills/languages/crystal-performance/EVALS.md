# Evals: crystal-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up crystal.”

**Pass when:**
- Release measured
- Structs used
- Allocations low

## Scenario 2: repair
**Prompt:** “Here is the current state: Measure non-release builds. Improve it.”

**Pass when:**
- The result moves toward: --release
- Release measured
- Structs used
- Allocations low

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Build with the release flag
- The agent says what it skipped and why
