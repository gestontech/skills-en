# Evals: scala-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle scala errors.”

**Pass when:**
- No null in Scala code
- Failures typed
- Exceptions only for unexpected cases

## Scenario 2: repair
**Prompt:** “Here is the current state: Return null on failure. Improve it.”

**Pass when:**
- The result moves toward: Return an Either
- No null in Scala code
- Failures typed
- Exceptions only for unexpected cases

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Option and Either for expected failures
- The agent says what it skipped and why
