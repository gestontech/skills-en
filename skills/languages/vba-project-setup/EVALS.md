# Evals: vba-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write maintainable vba.”

**Pass when:**
- Option Explicit on
- Code exported
- Procedures short

## Scenario 2: repair
**Prompt:** “Here is the current state: Macros recorded and left unedited. Improve it.”

**Pass when:**
- The result moves toward: Named procedures
- Option Explicit on
- Code exported
- Procedures short

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Always use Option Explicit
- The agent says what it skipped and why
