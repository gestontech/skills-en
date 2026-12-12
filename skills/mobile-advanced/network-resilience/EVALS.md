# Evals: network-resilience

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: cope with bad connections.”

**Pass when:**
- Set timeouts and retries with backoff
- Cache the last good data
- Show offline status clearly

## Scenario 2: repair
**Prompt:** “Here is the current state: Crash when the request fails. Improve it.”

**Pass when:**
- The result moves toward: Cached screen with a retry banner
- Set timeouts and retries with backoff
- Cache the last good data
- Show offline status clearly

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Set timeouts and retries with backoff
- The agent says what it skipped and why
