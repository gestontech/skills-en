# Evals: background-jobs

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run slow work off the request.”

**Pass when:**
- Move slow work out of the request
- Make jobs idempotent
- Retry with a limit and backoff

## Scenario 2: repair
**Prompt:** “Here is the current state: Send the email inside the request handler. Improve it.”

**Pass when:**
- The result moves toward: Enqueue the email and respond immediately
- Move slow work out of the request
- Make jobs idempotent
- Retry with a limit and backoff

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Move slow work out of the request
- The agent says what it skipped and why
