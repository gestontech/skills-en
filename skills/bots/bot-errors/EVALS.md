# Evals: bot-errors

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle outages.”

**Pass when:**
- Catch every handler error
- Tell the user something went wrong and what to try
- Retry transient failures with backoff

## Scenario 2: repair
**Prompt:** “Here is the current state: The bot goes silent when the API is down. Improve it.”

**Pass when:**
- The result moves toward: Friendly error message and an alert to the owner
- Catch every handler error
- Tell the user something went wrong and what to try
- Retry transient failures with backoff

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Catch every handler error
- The agent says what it skipped and why
