# Evals: perl-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle perl errors.”

**Pass when:**
- Errors are objects
- Evals checked
- Messages clear

## Scenario 2: repair
**Prompt:** “Here is the current state: eval and ignore $@. Improve it.”

**Pass when:**
- The result moves toward: Check the error
- Errors are objects
- Evals checked
- Messages clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use die with objects
- The agent says what it skipped and why
