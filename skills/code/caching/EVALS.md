# Evals: caching

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: cache with care.”

**Pass when:**
- Cache only what is slow and reused
- Set an expiry for every entry
- Plan how to invalidate

## Scenario 2: repair
**Prompt:** “Here is the current state: Cache everything forever. Improve it.”

**Pass when:**
- The result moves toward: Product list cached for 5 minutes, cleared on update
- Cache only what is slow and reused
- Set an expiry for every entry
- Plan how to invalidate

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Cache only what is slow and reused
- The agent says what it skipped and why
