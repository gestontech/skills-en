# Evals: error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle errors without hiding them.”

**Pass when:**
- Handle errors where you can act on them
- Keep the original cause when you rethrow
- Fail fast on invalid state

## Scenario 2: repair
**Prompt:** “Here is the current state: catch (e) {} with nothing inside. Improve it.”

**Pass when:**
- The result moves toward: Log the error with context and return a clear message
- Handle errors where you can act on them
- Keep the original cause when you rethrow
- Fail fast on invalid state

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Handle errors where you can act on them
- The agent says what it skipped and why
