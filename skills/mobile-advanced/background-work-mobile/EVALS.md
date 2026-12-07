# Evals: background-work-mobile

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: do background work correctly.”

**Pass when:**
- Tasks resumable
- Battery impact measured
- Failures retried

## Scenario 2: repair
**Prompt:** “Here is the current state: Run a custom timer forever. Improve it.”

**Pass when:**
- The result moves toward: Use the system scheduler
- Tasks resumable
- Battery impact measured
- Failures retried

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the platform scheduler
- The agent says what it skipped and why
