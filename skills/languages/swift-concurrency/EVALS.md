# Evals: swift-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use swift concurrency safely.”

**Pass when:**
- No data races
- UI on main actor
- Tasks cancellable

## Scenario 2: repair
**Prompt:** “Here is the current state: Dispatch queues mixed with actors. Improve it.”

**Pass when:**
- The result moves toward: Actors
- No data races
- UI on main actor
- Tasks cancellable

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use async and await
- The agent says what it skipped and why
