# Evals: secrets-env

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect keys.”

**Pass when:**
- .env is in .gitignore
- No key in history
- Leaked key revoked

## Scenario 2: repair
**Prompt:** “Here is the current state: Key written in the file. Improve it.”

**Pass when:**
- The result moves toward: Read from an environment variable
- .env is in .gitignore
- No key in history
- Leaked key revoked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: No key in code
- The agent says what it skipped and why
