# Evals: product-descriptions

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: descriptions that sell.”

**Pass when:**
- Benefit in the first line
- Short sentences
- Clear button

## Scenario 2: repair
**Prompt:** “Here is the current state: List of 20 features. Improve it.”

**Pass when:**
- The result moves toward: Three benefits
- Benefit in the first line
- Short sentences
- Clear button

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Benefit before feature
- The agent says what it skipped and why
