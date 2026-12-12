# Evals: checkout-flow

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a checkout that converts.”

**Pass when:**
- Ask for as little as possible
- Show the total, taxes and fees early
- Offer familiar payment methods

## Scenario 2: repair
**Prompt:** “Here is the current state: A five-page checkout with surprise fees. Improve it.”

**Pass when:**
- The result moves toward: One page, visible total and wallet payments
- Ask for as little as possible
- Show the total, taxes and fees early
- Offer familiar payment methods

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask for as little as possible
- The agent says what it skipped and why
