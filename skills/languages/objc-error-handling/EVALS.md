# Evals: objc-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle objective-c errors.”

**Pass when:**
- Errors checked
- Exceptions rare
- Messages clear

## Scenario 2: repair
**Prompt:** “Here is the current state: Use exceptions for normal failures. Improve it.”

**Pass when:**
- The result moves toward: NSError out parameter
- Errors checked
- Exceptions rare
- Messages clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Return NSError through an out parameter
- The agent says what it skipped and why
