# Evals: julia-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle julia errors.”

**Pass when:**
- Exceptions specific
- Arguments checked
- Messages clear

## Scenario 2: repair
**Prompt:** “Here is the current state: Catch everything and continue. Improve it.”

**Pass when:**
- The result moves toward: Catch the expected type
- Exceptions specific
- Arguments checked
- Messages clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Throw specific exception types
- The agent says what it skipped and why
