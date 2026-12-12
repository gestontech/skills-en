# Evals: refund-policy

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write a clear refund policy.”

**Pass when:**
- State the conditions and the time limit
- Explain how to ask
- Say how long refunds take

## Scenario 2: repair
**Prompt:** “Here is the current state: No policy, so every case is an argument. Improve it.”

**Pass when:**
- The result moves toward: Refunds within 14 days via support, paid in 5 days
- State the conditions and the time limit
- Explain how to ask
- Say how long refunds take

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: State the conditions and the time limit
- The agent says what it skipped and why
