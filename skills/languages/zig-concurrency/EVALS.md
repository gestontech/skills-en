# Evals: zig-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use threads carefully in zig.”

**Pass when:**
- Ownership documented
- Mutexes used
- Races tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Shared mutable state without locks. Improve it.”

**Pass when:**
- The result moves toward: Mutex-protected state
- Ownership documented
- Mutexes used
- Races tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use std.Thread
- The agent says what it skipped and why
