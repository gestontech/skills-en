# Evals: color-grading-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: consistent color.”

**Pass when:**
- Scopes checked
- Shots matched
- Look consistent

## Scenario 2: repair
**Prompt:** “Here is the current state: Heavy filter on every clip. Improve it.”

**Pass when:**
- The result moves toward: Correct then style
- Scopes checked
- Shots matched
- Look consistent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Correct exposure and white balance first
- The agent says what it skipped and why
