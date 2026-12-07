# Evals: powershell-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write maintainable powershell.”

**Pass when:**
- Strict mode on
- Errors stop scripts
- Functions documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Long script with global variables. Improve it.”

**Pass when:**
- The result moves toward: A module with functions
- Strict mode on
- Errors stop scripts
- Functions documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Set strict mode
- The agent says what it skipped and why
