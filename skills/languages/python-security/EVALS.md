# Evals: python-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid python security traps.”

**Pass when:**
- No pickle of user data
- No shell injection
- Tokens from secrets

## Scenario 2: repair
**Prompt:** “Here is the current state: random for session tokens. Improve it.”

**Pass when:**
- The result moves toward: secrets.token_urlsafe
- No pickle of user data
- No shell injection
- Tokens from secrets

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never unpickle untrusted data
- The agent says what it skipped and why
