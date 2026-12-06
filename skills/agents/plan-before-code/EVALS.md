# Evals: plan-before-code

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: plan before writing.”

**Pass when:**
- Plan reviewed
- Steps are short
- Drift corrected

## Scenario 2: repair
**Prompt:** “Here is the current state: Write 2000 lines at once. Improve it.”

**Pass when:**
- The result moves toward: Step 1 tested, then step 2
- Plan reviewed
- Steps are short
- Drift corrected

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List the steps in five lines
- The agent says what it skipped and why
