# Evals: cpp-errors

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle errors in C++.”

**Pass when:**
- Use exceptions or expected types and manage resources with RAII
- Add context when you pass an error up
- Never swallow an error silently

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignore or hide the failure. Improve it.”

**Pass when:**
- The result moves toward: A specific error with context, handled where someone can act on it
- Use exceptions or expected types and manage resources with RAII
- Add context when you pass an error up
- Never swallow an error silently

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use exceptions or expected types and manage resources with RAII
- The agent says what it skipped and why
