# Evals: secrets-manager

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: store secrets centrally.”

**Pass when:**
- No secrets in images
- Rotation on
- Access logged

## Scenario 2: repair
**Prompt:** “Here is the current state: Secrets in environment files in git. Improve it.”

**Pass when:**
- The result moves toward: Fetch from the secrets service
- No secrets in images
- Rotation on
- Access logged

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a managed secrets service
- The agent says what it skipped and why
