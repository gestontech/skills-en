# Evals: retries-backoff

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: retry without causing storms.”

**Pass when:**
- Attempts capped
- Jitter added
- Permanent errors not retried

## Scenario 2: repair
**Prompt:** “Here is the current state: Retry instantly forever. Improve it.”

**Pass when:**
- The result moves toward: Backoff with jitter and a cap
- Attempts capped
- Jitter added
- Permanent errors not retried

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Retry only transient errors
- The agent says what it skipped and why
