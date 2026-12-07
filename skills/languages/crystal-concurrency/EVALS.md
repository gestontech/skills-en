# Evals: crystal-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use fibers and channels.”

**Pass when:**
- Channels used
- Fibers bounded
- State isolated

## Scenario 2: repair
**Prompt:** “Here is the current state: Share mutable state between fibers. Improve it.”

**Pass when:**
- The result moves toward: Channels
- Channels used
- Fibers bounded
- State isolated

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use fibers for concurrent I/O
- The agent says what it skipped and why
