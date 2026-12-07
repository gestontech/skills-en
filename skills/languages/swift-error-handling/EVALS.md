# Evals: swift-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle swift errors.”

**Pass when:**
- No force unwraps on external data
- Errors typed
- Failures surfaced

## Scenario 2: repair
**Prompt:** “Here is the current state: let value = dict[key]!. Improve it.”

**Pass when:**
- The result moves toward: guard let with a clear error
- No force unwraps on external data
- Errors typed
- Failures surfaced

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use throws and do-catch
- The agent says what it skipped and why
