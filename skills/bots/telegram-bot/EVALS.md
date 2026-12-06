# Evals: telegram-bot

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a solid telegram bot.”

**Pass when:**
- Webhook verified
- Commands registered
- Limits tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Polling loop with no error handling. Improve it.”

**Pass when:**
- The result moves toward: Webhook with retries
- Webhook verified
- Commands registered
- Limits tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the official Bot API
- The agent says what it skipped and why
