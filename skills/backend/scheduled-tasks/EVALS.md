# Evals: scheduled-tasks

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run jobs on a schedule.”

**Pass when:**
- Use a scheduler with locking
- Make each run safe to repeat
- Log start, end and result

## Scenario 2: repair
**Prompt:** “Here is the current state: Two servers both run the nightly job. Improve it.”

**Pass when:**
- The result moves toward: One locked job with an alert if it does not finish
- Use a scheduler with locking
- Make each run safe to repeat
- Log start, end and result

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a scheduler with locking
- The agent says what it skipped and why
