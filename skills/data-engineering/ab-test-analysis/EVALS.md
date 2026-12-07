# Evals: ab-test-analysis

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: analyze experiments correctly.”

**Pass when:**
- Primary metric set
- Sample size planned
- Intervals reported

## Scenario 2: repair
**Prompt:** “Here is the current state: Declare a win after two days. Improve it.”

**Pass when:**
- The result moves toward: Wait for the planned sample
- Primary metric set
- Sample size planned
- Intervals reported

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Fix the sample size beforehand
- The agent says what it skipped and why
