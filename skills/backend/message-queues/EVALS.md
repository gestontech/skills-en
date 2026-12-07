# Evals: message-queues

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use queues well.”

**Pass when:**
- Dead-letter queue exists
- Depth alert set
- Messages small

## Scenario 2: repair
**Prompt:** “Here is the current state: Messages that carry whole files. Improve it.”

**Pass when:**
- The result moves toward: Messages carry an id
- Dead-letter queue exists
- Depth alert set
- Messages small

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One message, one task
- The agent says what it skipped and why
