# Evals: api-authorization

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: check permissions on every request.”

**Pass when:**
- Object ownership verified
- Deny by default
- Tested with a different account

## Scenario 2: repair
**Prompt:** “Here is the current state: Check only that the user is logged in. Improve it.”

**Pass when:**
- The result moves toward: Check the user may access this object
- Object ownership verified
- Deny by default
- Tested with a different account

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Authorize on the server
- The agent says what it skipped and why
