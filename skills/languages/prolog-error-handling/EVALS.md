# Evals: prolog-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle prolog errors.”

**Pass when:**
- Instantiation checked
- Errors informative
- Failure distinct from error

## Scenario 2: repair
**Prompt:** “Here is the current state: Silent failure for bad input. Improve it.”

**Pass when:**
- The result moves toward: Throw an error
- Instantiation checked
- Errors informative
- Failure distinct from error

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check argument instantiation
- The agent says what it skipped and why
