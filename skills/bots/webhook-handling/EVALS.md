# Evals: webhook-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: receive webhooks safely.”

**Pass when:**
- Verify the signature of every request
- Respond quickly and process in the background
- Make handlers idempotent

## Scenario 2: repair
**Prompt:** “Here is the current state: Trust any POST sent to the URL. Improve it.”

**Pass when:**
- The result moves toward: Signature checked, 200 returned fast, work queued
- Verify the signature of every request
- Respond quickly and process in the background
- Make handlers idempotent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Verify the signature of every request
- The agent says what it skipped and why
