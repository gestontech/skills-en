# Evals: nim-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up nim.”

**Pass when:**
- Release measured
- Memory model chosen
- Copies avoided

## Scenario 2: repair
**Prompt:** “Here is the current state: Benchmark debug builds. Improve it.”

**Pass when:**
- The result moves toward: Release builds
- Release measured
- Memory model chosen
- Copies avoided

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Compile with the release flag for measurements
- The agent says what it skipped and why
