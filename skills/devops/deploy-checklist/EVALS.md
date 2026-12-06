# Evals: deploy-checklist

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: deploy without surprises.”

**Pass when:**
- Staging verified
- Migration ordered
- Monitoring watched

## Scenario 2: repair
**Prompt:** “Here is the current state: Deploy and close the laptop. Improve it.”

**Pass when:**
- The result moves toward: Deploy, watch, then leave
- Staging verified
- Migration ordered
- Monitoring watched

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run tests and build first
- The agent says what it skipped and why
