# Evals: shader-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle shader failures.”

**Pass when:**
- Logs surfaced
- Fallback exists
- Bindings checked

## Scenario 2: repair
**Prompt:** “Here is the current state: Black screen with no message. Improve it.”

**Pass when:**
- The result moves toward: Show the compile log
- Logs surfaced
- Fallback exists
- Bindings checked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Read compile and link logs
- The agent says what it skipped and why
