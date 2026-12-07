# Evals: pascal-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle pascal errors.”

**Pass when:**
- No leaks
- Cleanup guaranteed
- Exceptions specific

## Scenario 2: repair
**Prompt:** “Here is the current state: Create objects with no try finally. Improve it.”

**Pass when:**
- The result moves toward: try finally
- No leaks
- Cleanup guaranteed
- Exceptions specific

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use try finally to free objects
- The agent says what it skipped and why
