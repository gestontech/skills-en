# Evals: php-background-work

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: do slow work outside requests.”

**Pass when:**
- Requests under 1 second
- Jobs retry safely
- Locks used

## Scenario 2: repair
**Prompt:** “Here is the current state: Send email during the request. Improve it.”

**Pass when:**
- The result moves toward: Queue the job
- Requests under 1 second
- Jobs retry safely
- Locks used

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Queue slow tasks
- The agent says what it skipped and why
