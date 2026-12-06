# Evals: subscription-billing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: subscriptions without surprises.”

**Pass when:**
- Renewal reminder sent
- Cancel in two taps
- Dunning flow exists

## Scenario 2: repair
**Prompt:** “Here is the current state: Hidden cancel link. Improve it.”

**Pass when:**
- The result moves toward: Cancel in account settings
- Renewal reminder sent
- Cancel in two taps
- Dunning flow exists

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Show next charge date
- The agent says what it skipped and why
