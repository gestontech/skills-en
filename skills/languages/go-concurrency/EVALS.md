# Evals: go-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write safe concurrent Go.”

**Pass when:**
- Use goroutines with context for cancellation and channels for ownership
- Run tests with the race detector, go test -race
- Protect shared state or avoid sharing it

## Scenario 2: repair
**Prompt:** “Here is the current state: Share mutable state between tasks with no protection. Improve it.”

**Pass when:**
- The result moves toward: Tasks that share nothing mutable, can be cancelled and pass a race check
- Use goroutines with context for cancellation and channels for ownership
- Run tests with the race detector, go test -race
- Protect shared state or avoid sharing it

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use goroutines with context for cancellation and channels for ownership
- The agent says what it skipped and why
