# Evals: retries-backoff

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: retry without causing storms.”

**Pass when:**
- Retry only transient failures
- Use exponential backoff with jitter
- Set a maximum number of attempts

## Scenario 2: repair
**Prompt:** “Here is the current state: Retry instantly forever. Improve it.”

**Pass when:**
- The result moves toward: Wait 1, 2, 4 seconds with jitter and stop after five tries
- Retry only transient failures
- Use exponential backoff with jitter
- Set a maximum number of attempts

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Retry only transient failures
- The agent says what it skipped and why
