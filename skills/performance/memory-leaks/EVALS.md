# Evals: memory-leaks

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: find and prevent leaks.”

**Pass when:**
- Watch memory over time
- Remove listeners and timers you add
- Avoid unbounded caches

## Scenario 2: repair
**Prompt:** “Here is the current state: A global array that only ever grows. Improve it.”

**Pass when:**
- The result moves toward: A bounded cache and cleanup on unmount
- Watch memory over time
- Remove listeners and timers you add
- Avoid unbounded caches

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Watch memory over time
- The agent says what it skipped and why
