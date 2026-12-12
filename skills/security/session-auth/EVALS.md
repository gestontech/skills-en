# Evals: session-auth

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: safe sessions.”

**Pass when:**
- Use long random session ids
- Set Secure, HttpOnly and SameSite cookies
- Regenerate the id after login

## Scenario 2: repair
**Prompt:** “Here is the current state: Session id equal to the user id in a plain cookie. Improve it.”

**Pass when:**
- The result moves toward: Random id, secure cookie flags and expiry
- Use long random session ids
- Set Secure, HttpOnly and SameSite cookies
- Regenerate the id after login

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use long random session ids
- The agent says what it skipped and why
