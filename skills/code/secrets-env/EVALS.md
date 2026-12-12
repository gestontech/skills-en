# Evals: secrets-env

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect keys.”

**Pass when:**
- Keep secrets out of the repository
- Load them from environment or a secret manager
- Use separate secrets per environment

## Scenario 2: repair
**Prompt:** “Here is the current state: API key committed in config.js. Improve it.”

**Pass when:**
- The result moves toward: Key in an environment variable, listed in .env.example only
- Keep secrets out of the repository
- Load them from environment or a secret manager
- Use separate secrets per environment

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep secrets out of the repository
- The agent says what it skipped and why
