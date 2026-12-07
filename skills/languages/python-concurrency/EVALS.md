# Evals: python-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: pick the right concurrency model.”

**Pass when:**
- No blocking calls in async code
- Timeouts set
- CPU work in processes

## Scenario 2: repair
**Prompt:** “Here is the current state: Threads for heavy computation. Improve it.”

**Pass when:**
- The result moves toward: Process pool for CPU work
- No blocking calls in async code
- Timeouts set
- CPU work in processes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use asyncio for many network waits
- The agent says what it skipped and why
