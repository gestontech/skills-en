# Evals: dashboards

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: dashboards that get used.”

**Pass when:**
- Question stated
- Units labeled
- Refresh date visible

## Scenario 2: repair
**Prompt:** “Here is the current state: Thirty unlabeled charts. Improve it.”

**Pass when:**
- The result moves toward: Six charts that answer one question
- Question stated
- Units labeled
- Refresh date visible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One question per dashboard
- The agent says what it skipped and why
