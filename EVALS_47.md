# Evals: webhook-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: design webhooks consumers can trust.”

**Pass when:**
- Signatures documented
- Retries bounded
- Replay available

## Scenario 2: repair
**Prompt:** “Here is the current state: Unsigned fire-and-forget. Improve it.”

**Pass when:**
- The result moves toward: Signed, retried events
- Signatures documented
- Retries bounded
- Replay available

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Sign every payload
- The agent says what it skipped and why
