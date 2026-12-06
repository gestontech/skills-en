# Evals: issue-templates

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: issue templates.”

**Pass when:**
- Templates active
- Labels created
- Link present

## Scenario 2: repair
**Prompt:** “Here is the current state: Free-form ticket with no context. Improve it.”

**Pass when:**
- The result moves toward: Template with reproduction steps
- Templates active
- Labels created
- Link present

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Template for bug and idea
- The agent says what it skipped and why
