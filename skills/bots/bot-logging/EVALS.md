# Evals: bot-logging

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep a useful trace.”

**Pass when:**
- Log the event type, user id hash and outcome
- Keep message content out of logs
- Use levels and a request id

## Scenario 2: repair
**Prompt:** “Here is the current state: Print full message text with phone numbers. Improve it.”

**Pass when:**
- The result moves toward: Structured logs with hashed ids and outcomes
- Log the event type, user id hash and outcome
- Keep message content out of logs
- Use levels and a request id

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Log the event type, user id hash and outcome
- The agent says what it skipped and why
