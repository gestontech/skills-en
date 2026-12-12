# Evals: fsharp-errors

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle errors in F#.”

**Pass when:**
- Use Result and Option instead of exceptions for expected failures
- Add context when you pass an error up
- Never swallow an error silently

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignore or hide the failure. Improve it.”

**Pass when:**
- The result moves toward: A specific error with context, handled where someone can act on it
- Use Result and Option instead of exceptions for expected failures
- Add context when you pass an error up
- Never swallow an error silently

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Result and Option instead of exceptions for expected failures
- The agent says what it skipped and why
