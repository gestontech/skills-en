# Evals: python-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle python errors precisely.”

**Pass when:**
- No bare except
- Causes preserved
- Errors carry context

## Scenario 2: repair
**Prompt:** “Here is the current state: except: pass. Improve it.”

**Pass when:**
- The result moves toward: Catch the expected exception and log it
- No bare except
- Causes preserved
- Errors carry context

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Catch specific exceptions
- The agent says what it skipped and why
