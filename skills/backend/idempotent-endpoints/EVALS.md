# Evals: idempotent-endpoints

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make retries safe.”

**Pass when:**
- Accept an idempotency key for unsafe operations
- Store the first result and return it again
- Make PUT and DELETE naturally repeatable

## Scenario 2: repair
**Prompt:** “Here is the current state: A retry creates two charges. Improve it.”

**Pass when:**
- The result moves toward: The same key returns the same result
- Accept an idempotency key for unsafe operations
- Store the first result and return it again
- Make PUT and DELETE naturally repeatable

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Accept an idempotency key for unsafe operations
- The agent says what it skipped and why
