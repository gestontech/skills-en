# Evals: estimating-work

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: estimate honestly.”

**Pass when:**
- Ranges given
- Risks named
- Estimates compared afterward

## Scenario 2: repair
**Prompt:** “Here is the current state: “Two days” for something unknown. Improve it.”

**Pass when:**
- The result moves toward: “Two to five days, depends on the API”
- Ranges given
- Risks named
- Estimates compared afterward

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Break work into pieces under a day
- The agent says what it skipped and why
