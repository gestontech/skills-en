# Evals: plan-before-code

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: plan before writing.”

**Pass when:**
- Ask for a plan before any edits
- Review and correct the plan
- Agree on the files to change

## Scenario 2: repair
**Prompt:** “Here is the current state: Start coding immediately. Improve it.”

**Pass when:**
- The result moves toward: A five-line plan approved before the first edit
- Ask for a plan before any edits
- Review and correct the plan
- Agree on the files to change

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask for a plan before any edits
- The agent says what it skipped and why
