# Evals: vba-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle vba errors.”

**Pass when:**
- Cleanup in one place
- Messages clear
- Errors logged

## Scenario 2: repair
**Prompt:** “Here is the current state: On Error Resume Next everywhere. Improve it.”

**Pass when:**
- The result moves toward: Handler label
- Cleanup in one place
- Messages clear
- Errors logged

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use On Error GoTo with a handler label
- The agent says what it skipped and why
