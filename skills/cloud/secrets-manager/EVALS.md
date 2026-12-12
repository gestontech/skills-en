# Evals: secrets-manager

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: store secrets centrally.”

**Pass when:**
- Store secrets in a managed vault
- Grant access per service
- Rotate automatically

## Scenario 2: repair
**Prompt:** “Here is the current state: A password in an environment file in the repo. Improve it.”

**Pass when:**
- The result moves toward: The app fetches secrets from the vault at startup
- Store secrets in a managed vault
- Grant access per service
- Rotate automatically

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Store secrets in a managed vault
- The agent says what it skipped and why
