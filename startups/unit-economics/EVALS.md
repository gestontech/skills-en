# Evals: unit-economics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: know whether each sale makes money.”

**Pass when:**
- CAC known
- LTV estimated
- Payback under 12 months

## Scenario 2: repair
**Prompt:** “Here is the current state: Count revenue and ignore costs. Improve it.”

**Pass when:**
- The result moves toward: Margin per customer
- CAC known
- LTV estimated
- Payback under 12 months

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Calculate customer acquisition cost
- The agent says what it skipped and why
