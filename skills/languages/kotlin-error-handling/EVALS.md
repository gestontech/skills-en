# Evals: kotlin-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle kotlin errors.”

**Pass when:**
- No !! on external data
- Failures typed
- Cancellation propagates

## Scenario 2: repair
**Prompt:** “Here is the current state: value!!. Improve it.”

**Pass when:**
- The result moves toward: Safe call with a clear fallback
- No !! on external data
- Failures typed
- Cancellation propagates

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Avoid the double-bang operator
- The agent says what it skipped and why
