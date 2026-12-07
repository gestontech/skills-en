# Evals: ci-secrets-safety

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect secrets in pipelines.”

**Pass when:**
- Secrets masked
- Tokens scoped
- Forks cannot access secrets

## Scenario 2: repair
**Prompt:** “Here is the current state: Print environment variables in logs. Improve it.”

**Pass when:**
- The result moves toward: Masked values only
- Secrets masked
- Tokens scoped
- Forks cannot access secrets

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use scoped, short-lived credentials
- The agent says what it skipped and why
