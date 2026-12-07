# Evals: groovy-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle groovy errors.”

**Pass when:**
- No empty catch
- Messages clear
- Nulls handled

## Scenario 2: repair
**Prompt:** “Here is the current state: Chains of dots with no null checks. Improve it.”

**Pass when:**
- The result moves toward: Safe navigation
- No empty catch
- Messages clear
- Nulls handled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Catch specific exceptions
- The agent says what it skipped and why
