# Evals: background-jobs

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run slow work off the request.”

**Pass when:**
- Request returns fast
- Failed jobs visible
- Retries bounded

## Scenario 2: repair
**Prompt:** “Here is the current state: Send email inside the request. Improve it.”

**Pass when:**
- The result moves toward: Queue the email job
- Request returns fast
- Failed jobs visible
- Retries bounded

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Queue anything over 1 second
- The agent says what it skipped and why
