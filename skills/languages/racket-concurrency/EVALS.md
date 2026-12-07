# Evals: racket-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use racket concurrency.”

**Pass when:**
- Channels used
- Places isolated
- No shared mutation

## Scenario 2: repair
**Prompt:** “Here is the current state: Shared mutable hash tables. Improve it.”

**Pass when:**
- The result moves toward: Channels
- Channels used
- Places isolated
- No shared mutation

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use threads for I/O
- The agent says what it skipped and why
