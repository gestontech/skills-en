# Evals: churn-interviews

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: learn why people leave.”

**Pass when:**
- Reasons categorized
- Counts reviewed monthly
- Fixes tracked

## Scenario 2: repair
**Prompt:** “Here is the current state: Assume it was the price. Improve it.”

**Pass when:**
- The result moves toward: Ask why
- Reasons categorized
- Counts reviewed monthly
- Fixes tracked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask within a week of cancellation
- The agent says what it skipped and why
