# Evals: javascript-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run async work well.”

**Pass when:**
- Parallel where independent
- Cancellation supported
- No long sync loops

## Scenario 2: repair
**Prompt:** “Here is the current state: Await in a loop for independent calls. Improve it.”

**Pass when:**
- The result moves toward: Promise.all
- Parallel where independent
- Cancellation supported
- No long sync loops

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Promise.all for independent tasks
- The agent says what it skipped and why
