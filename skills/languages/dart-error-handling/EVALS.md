# Evals: dart-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle dart errors.”

**Pass when:**
- Global handlers set
- No silent failures
- User sees a clear message

## Scenario 2: repair
**Prompt:** “Here is the current state: Unhandled future errors. Improve it.”

**Pass when:**
- The result moves toward: Handled and logged
- Global handlers set
- No silent failures
- User sees a clear message

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use try and catch around awaited calls
- The agent says what it skipped and why
