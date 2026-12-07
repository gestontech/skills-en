# Evals: dart-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: secure flutter apps.”

**Pass when:**
- Secure storage used
- No keys in source
- HTTPS enforced

## Scenario 2: repair
**Prompt:** “Here is the current state: API key in the code. Improve it.”

**Pass when:**
- The result moves toward: Server-held keys
- Secure storage used
- No keys in source
- HTTPS enforced

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Store secrets with secure storage
- The agent says what it skipped and why
