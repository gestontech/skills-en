# Evals: powershell-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up powershell.”

**Pass when:**
- Collections efficient
- Filters early
- Timings recorded

## Scenario 2: repair
**Prompt:** “Here is the current state: Array += in a large loop. Improve it.”

**Pass when:**
- The result moves toward: Use a list
- Collections efficient
- Filters early
- Timings recorded

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Avoid adding to arrays in loops
- The agent says what it skipped and why
