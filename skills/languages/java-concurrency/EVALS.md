# Evals: java-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write safe concurrent Java.”

**Pass when:**
- Prefer executors and virtual threads to raw threads
- Use immutable objects and java.util.concurrent classes
- Protect shared state or avoid sharing it

## Scenario 2: repair
**Prompt:** “Here is the current state: Share mutable state between tasks with no protection. Improve it.”

**Pass when:**
- The result moves toward: Tasks that share nothing mutable, can be cancelled and pass a race check
- Prefer executors and virtual threads to raw threads
- Use immutable objects and java.util.concurrent classes
- Protect shared state or avoid sharing it

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Prefer executors and virtual threads to raw threads
- The agent says what it skipped and why
