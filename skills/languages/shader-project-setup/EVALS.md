# Evals: shader-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: organize shader code.”

**Pass when:**
- Versions declared
- Includes shared
- Interfaces documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Duplicate code in every shader. Improve it.”

**Pass when:**
- The result moves toward: Shared includes
- Versions declared
- Includes shared
- Interfaces documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Declare the shader version
- The agent says what it skipped and why
