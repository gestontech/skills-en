# Evals: memory-leaks

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: find and prevent leaks.”

**Pass when:**
- Memory flat over 24 hours
- Caches have limits
- Listeners cleaned

## Scenario 2: repair
**Prompt:** “Here is the current state: Unbounded cache growth. Improve it.”

**Pass when:**
- The result moves toward: Cache with a size limit
- Memory flat over 24 hours
- Caches have limits
- Listeners cleaned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Remove listeners and timers
- The agent says what it skipped and why
