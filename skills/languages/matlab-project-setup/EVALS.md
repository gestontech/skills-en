# Evals: matlab-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: organize a matlab project.”

**Pass when:**
- Paths managed by the project
- Toolboxes listed
- Functions in files

## Scenario 2: repair
**Prompt:** “Here is the current state: Scripts that clear everything first. Improve it.”

**Pass when:**
- The result moves toward: Functions with arguments
- Paths managed by the project
- Toolboxes listed
- Functions in files

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a MATLAB Project
- The agent says what it skipped and why
