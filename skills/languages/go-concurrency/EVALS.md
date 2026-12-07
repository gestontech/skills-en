# Evals: go-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use goroutines safely.”

**Pass when:**
- No goroutine leaks
- Cancellation works
- Race detector clean

## Scenario 2: repair
**Prompt:** “Here is the current state: Start goroutines with no way to stop them. Improve it.”

**Pass when:**
- The result moves toward: Context cancellation
- No goroutine leaks
- Cancellation works
- Race detector clean

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pass a context to every goroutine
- The agent says what it skipped and why
