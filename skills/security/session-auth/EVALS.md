# Evals: session-auth

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: safe sessions.”

**Pass when:**
- Cookie secured
- Expiry tested
- Logout effective

## Scenario 2: repair
**Prompt:** “Here is the current state: Token in local storage. Improve it.”

**Pass when:**
- The result moves toward: HttpOnly cookie
- Cookie secured
- Expiry tested
- Logout effective

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: HttpOnly and Secure cookies
- The agent says what it skipped and why
