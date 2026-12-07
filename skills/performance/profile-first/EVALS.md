# Evals: profile-first

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: measure before optimizing.”

**Pass when:**
- Before and after numbers recorded
- One change at a time
- Bottleneck confirmed

## Scenario 2: repair
**Prompt:** “Here is the current state: Optimize a guess. Improve it.”

**Pass when:**
- The result moves toward: Profile and fix the slowest function
- Before and after numbers recorded
- One change at a time
- Bottleneck confirmed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Profile real workloads
- The agent says what it skipped and why
