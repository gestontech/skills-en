# Evals: scheduled-tasks

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run jobs on a schedule.”

**Pass when:**
- No overlapping runs
- Missed run alerts
- Runs logged

## Scenario 2: repair
**Prompt:** “Here is the current state: Two copies run at once. Improve it.”

**Pass when:**
- The result moves toward: One lock holder runs it
- No overlapping runs
- Missed run alerts
- Runs logged

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Make each run idempotent
- The agent says what it skipped and why
