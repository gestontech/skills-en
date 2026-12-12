# Evals: in-app-purchases

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle purchases correctly.”

**Pass when:**
- Verify receipts on the server
- Restore purchases
- Show prices from the store

## Scenario 2: repair
**Prompt:** “Here is the current state: Trust the client to say it paid. Improve it.”

**Pass when:**
- The result moves toward: Server-side receipt validation
- Verify receipts on the server
- Restore purchases
- Show prices from the store

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Verify receipts on the server
- The agent says what it skipped and why
