# Evals: lisp-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use the condition system.”

**Pass when:**
- Conditions defined
- Restarts offered
- Errors visible

## Scenario 2: repair
**Prompt:** “Here is the current state: ignore-errors everywhere. Improve it.”

**Pass when:**
- The result moves toward: handler-case
- Conditions defined
- Restarts offered
- Errors visible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define condition types
- The agent says what it skipped and why
