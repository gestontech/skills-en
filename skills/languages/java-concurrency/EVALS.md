# Evals: java-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write safe concurrent java.”

**Pass when:**
- No raw threads
- Timeouts set
- Shared state minimized

## Scenario 2: repair
**Prompt:** “Here is the current state: new Thread for every task. Improve it.”

**Pass when:**
- The result moves toward: Executor service
- No raw threads
- Timeouts set
- Shared state minimized

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use executors, not raw threads
- The agent says what it skipped and why
