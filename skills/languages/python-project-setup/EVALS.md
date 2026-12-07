# Evals: python-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a python project cleanly.”

**Pass when:**
- Environment reproducible
- Version pinned
- Imports work after install

## Scenario 2: repair
**Prompt:** “Here is the current state: Install packages globally. Improve it.”

**Pass when:**
- The result moves toward: A virtual environment per project
- Environment reproducible
- Version pinned
- Imports work after install

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use one virtual environment per project
- The agent says what it skipped and why
