# Evals: powershell-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run work in parallel.”

**Pass when:**
- Throttle set
- No shared mutation
- Errors collected

## Scenario 2: repair
**Prompt:** “Here is the current state: Start dozens of jobs with no limit. Improve it.”

**Pass when:**
- The result moves toward: ThrottleLimit
- Throttle set
- No shared mutation
- Errors collected

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use ForEach-Object Parallel in PowerShell 7
- The agent says what it skipped and why
