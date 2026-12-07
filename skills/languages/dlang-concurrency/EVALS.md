# Evals: dlang-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use d concurrency.”

**Pass when:**
- Shared marked
- Immutability used
- No races

## Scenario 2: repair
**Prompt:** “Here is the current state: Unmarked shared state. Improve it.”

**Pass when:**
- The result moves toward: immutable and shared
- Shared marked
- Immutability used
- No races

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use std.parallelism for data parallelism
- The agent says what it skipped and why
