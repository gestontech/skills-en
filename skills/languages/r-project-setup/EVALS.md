# Evals: r-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up an r project.”

**Pass when:**
- Paths relative
- Data separate
- Workflow written

## Scenario 2: repair
**Prompt:** “Here is the current state: setwd with an absolute path. Improve it.”

**Pass when:**
- The result moves toward: here()
- Paths relative
- Data separate
- Workflow written

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use an RStudio or Posit project
- The agent says what it skipped and why
