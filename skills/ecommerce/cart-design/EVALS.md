# Evals: cart-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a cart people finish.”

**Pass when:**
- Edits easy
- Cart persists
- Guest path exists

## Scenario 2: repair
**Prompt:** “Here is the current state: Force account creation. Improve it.”

**Pass when:**
- The result moves toward: Guest checkout
- Edits easy
- Cart persists
- Guest path exists

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Show totals and shipping early
- The agent says what it skipped and why
