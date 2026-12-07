# Evals: java-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle java exceptions.”

**Pass when:**
- Resources closed
- Causes kept
- No empty catch

## Scenario 2: repair
**Prompt:** “Here is the current state: catch (Exception e) {}. Improve it.”

**Pass when:**
- The result moves toward: Catch the specific exception
- Resources closed
- Causes kept
- No empty catch

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use try-with-resources
- The agent says what it skipped and why
