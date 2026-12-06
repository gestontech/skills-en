# Evals: pricing-strategy

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set your prices.”

**Pass when:**
- Price tested
- Plans comparable
- Value is clear

## Scenario 2: repair
**Prompt:** “Here is the current state: Random price. Improve it.”

**Pass when:**
- The result moves toward: Price tied to the customer’s gain
- Price tested
- Plans comparable
- Value is clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Start from the customer’s value
- The agent says what it skipped and why
