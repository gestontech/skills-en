# Evals: ci-secrets-safety

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect secrets in pipelines.”

**Pass when:**
- Use the CI secret store, never the repository
- Limit secrets to the jobs that need them
- Hide secrets from logs

## Scenario 2: repair
**Prompt:** “Here is the current state: A token printed in the build log. Improve it.”

**Pass when:**
- The result moves toward: Scoped secret available only on the main branch
- Use the CI secret store, never the repository
- Limit secrets to the jobs that need them
- Hide secrets from logs

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the CI secret store, never the repository
- The agent says what it skipped and why
