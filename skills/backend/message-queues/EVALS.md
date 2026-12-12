# Evals: message-queues

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use queues well.”

**Pass when:**
- Keep messages small and self-contained
- Acknowledge only after success
- Send failures to a dead-letter queue

## Scenario 2: repair
**Prompt:** “Here is the current state: Delete the message before processing it. Improve it.”

**Pass when:**
- The result moves toward: Ack after success, dead-letter after five failures
- Keep messages small and self-contained
- Acknowledge only after success
- Send failures to a dead-letter queue

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep messages small and self-contained
- The agent says what it skipped and why
