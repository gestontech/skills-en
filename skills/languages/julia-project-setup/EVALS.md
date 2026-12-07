# Evals: julia-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a julia project.”

**Pass when:**
- Environment reproducible
- Compat set
- Package structured

## Scenario 2: repair
**Prompt:** “Here is the current state: Install packages into the global environment. Improve it.”

**Pass when:**
- The result moves toward: Project environment
- Environment reproducible
- Compat set
- Package structured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a project environment with Project.toml
- The agent says what it skipped and why
