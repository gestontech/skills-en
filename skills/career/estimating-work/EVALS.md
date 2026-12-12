# Evals: estimating-work

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: estimate honestly.”

**Pass when:**
- Break the work into small pieces
- Give a range, not one number
- State the assumptions

## Scenario 2: repair
**Prompt:** “Here is the current state: It will take two days, promise. Improve it.”

**Pass when:**
- The result moves toward: Three to five days if the API does not change
- Break the work into small pieces
- Give a range, not one number
- State the assumptions

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Break the work into small pieces
- The agent says what it skipped and why
