# Evals: api-authorization

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: check permissions on every request.”

**Pass when:**
- Check permissions on every request on the server
- Deny by default
- Verify object ownership, not only the role

## Scenario 2: repair
**Prompt:** “Here is the current state: Hide the button and trust the client. Improve it.”

**Pass when:**
- The result moves toward: GET /orders/42 returns 404 unless the order belongs to you
- Check permissions on every request on the server
- Deny by default
- Verify object ownership, not only the role

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check permissions on every request on the server
- The agent says what it skipped and why
