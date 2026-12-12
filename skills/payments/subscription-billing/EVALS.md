# Evals: subscription-billing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: subscriptions without surprises.”

**Pass when:**
- Show price, renewal date and cancel path clearly
- Remind people before renewal
- Retry failed payments with notice

## Scenario 2: repair
**Prompt:** “Here is the current state: Renew silently and hide the cancel button. Improve it.”

**Pass when:**
- The result moves toward: Renewal email and a one-click cancel
- Show price, renewal date and cancel path clearly
- Remind people before renewal
- Retry failed payments with notice

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Show price, renewal date and cancel path clearly
- The agent says what it skipped and why
