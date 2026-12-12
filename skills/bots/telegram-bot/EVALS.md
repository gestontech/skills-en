# Evals: telegram-bot

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a solid Telegram bot.”

**Pass when:**
- Use webhooks in production, polling in development
- Validate the secret token on webhooks
- Use inline keyboards for choices

## Scenario 2: repair
**Prompt:** “Here is the current state: Polling with no error handling on a small server. Improve it.”

**Pass when:**
- The result moves toward: Webhook with secret header and inline keyboards
- Use webhooks in production, polling in development
- Validate the secret token on webhooks
- Use inline keyboards for choices

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use webhooks in production, polling in development
- The agent says what it skipped and why
