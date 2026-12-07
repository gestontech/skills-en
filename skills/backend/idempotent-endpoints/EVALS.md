# Evals: idempotent-endpoints

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make retries safe.”

**Pass when:**
- Duplicate request tested
- Key stored
- No double charge

## Scenario 2: repair
**Prompt:** “Here is the current state: Retry creates a second order. Improve it.”

**Pass when:**
- The result moves toward: Retry returns the first order
- Duplicate request tested
- Key stored
- No double charge

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Accept an idempotency key
- The agent says what it skipped and why
