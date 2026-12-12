# Evals: password-reset-flow

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: reset passwords safely.”

**Pass when:**
- Send a single-use token with a short expiry
- Do not reveal whether the account exists
- Invalidate sessions after the reset

## Scenario 2: repair
**Prompt:** “Here is the current state: Email the old password or a guessable link. Improve it.”

**Pass when:**
- The result moves toward: Random token valid for 15 minutes, used once
- Send a single-use token with a short expiry
- Do not reveal whether the account exists
- Invalidate sessions after the reset

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Send a single-use token with a short expiry
- The agent says what it skipped and why
