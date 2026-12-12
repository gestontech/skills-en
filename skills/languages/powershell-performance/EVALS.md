# Evals: powershell-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up PowerShell code.”

**Pass when:**
- Profile with Measure-Command and Trace-Command before changing code
- Filter early and avoid slow pipelines on large data
- Change one thing and measure again

## Scenario 2: repair
**Prompt:** “Here is the current state: Optimize the part that looks slow without measuring. Improve it.”

**Pass when:**
- The result moves toward: A profile from Measure-Command and Trace-Command and one measured change
- Profile with Measure-Command and Trace-Command before changing code
- Filter early and avoid slow pipelines on large data
- Change one thing and measure again

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Profile with Measure-Command and Trace-Command before changing code
- The agent says what it skipped and why
