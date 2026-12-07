# Evals: elm-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle elm failures.”

**Pass when:**
- No unhandled cases
- Decoders strict
- Errors visible

## Scenario 2: repair
**Prompt:** “Here is the current state: Default values that hide errors. Improve it.”

**Pass when:**
- The result moves toward: Show the failure
- No unhandled cases
- Decoders strict
- Errors visible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Maybe and Result
- The agent says what it skipped and why
