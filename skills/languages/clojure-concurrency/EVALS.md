# Evals: clojure-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use clojure state tools.”

**Pass when:**
- Right tool per case
- No shared mutation
- Pipelines bounded

## Scenario 2: repair
**Prompt:** “Here is the current state: Mutable Java objects shared across threads. Improve it.”

**Pass when:**
- The result moves toward: Atoms and immutable data
- Right tool per case
- No shared mutation
- Pipelines bounded

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use atoms for independent state
- The agent says what it skipped and why
