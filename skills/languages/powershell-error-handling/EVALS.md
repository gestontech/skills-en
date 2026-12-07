# Evals: powershell-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle powershell errors.”

**Pass when:**
- Errors catchable
- Cleanup in finally
- Exit codes meaningful

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignore errors silently. Improve it.”

**Pass when:**
- The result moves toward: try catch with logging
- Errors catchable
- Cleanup in finally
- Exit codes meaningful

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use try, catch and finally
- The agent says what it skipped and why
