# Evals: dlang-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up d.”

**Pass when:**
- Release compiler used
- Allocations known
- Profile reviewed

## Scenario 2: repair
**Prompt:** “Here is the current state: Optimize with the reference compiler only. Improve it.”

**Pass when:**
- The result moves toward: LDC release
- Release compiler used
- Allocations known
- Profile reviewed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use LDC or GDC for release builds
- The agent says what it skipped and why
