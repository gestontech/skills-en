# Evals: prolog-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use prolog threads carefully.”

**Pass when:**
- Queues used
- Dynamic facts guarded
- No races

## Scenario 2: repair
**Prompt:** “Here is the current state: Assert shared facts from many threads. Improve it.”

**Pass when:**
- The result moves toward: Message queues
- Queues used
- Dynamic facts guarded
- No races

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use message queues between threads
- The agent says what it skipped and why
