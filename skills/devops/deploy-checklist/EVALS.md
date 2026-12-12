# Evals: deploy-checklist

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: deploy without surprises.”

**Pass when:**
- Run tests and build on a clean machine
- Back up and check migrations
- Deploy to staging first

## Scenario 2: repair
**Prompt:** “Here is the current state: Deploy from a laptop on Friday evening. Improve it.”

**Pass when:**
- The result moves toward: Staging check, backup, deploy, smoke test
- Run tests and build on a clean machine
- Back up and check migrations
- Deploy to staging first

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run tests and build on a clean machine
- The agent says what it skipped and why
