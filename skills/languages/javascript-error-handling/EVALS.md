# Evals: javascript-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle javascript errors.”

**Pass when:**
- No unhandled rejections
- Errors are Error instances
- Causes kept

## Scenario 2: repair
**Prompt:** “Here is the current state: throw “failed”. Improve it.”

**Pass when:**
- The result moves toward: throw new Error with cause
- No unhandled rejections
- Errors are Error instances
- Causes kept

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use try and catch around await
- The agent says what it skipped and why
