# Evals: ada-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle ada errors.”

**Pass when:**
- Ranges constrained
- Contracts present
- Boundaries handled

## Scenario 2: repair
**Prompt:** “Here is the current state: Unchecked values. Improve it.”

**Pass when:**
- The result moves toward: Range types
- Ranges constrained
- Contracts present
- Boundaries handled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use exceptions for exceptional events
- The agent says what it skipped and why
