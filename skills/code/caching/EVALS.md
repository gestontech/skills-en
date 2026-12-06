# Evals: caching

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: cache with care.”

**Pass when:**
- Hit rate measured
- Expiry set
- No private data shared

## Scenario 2: repair
**Prompt:** “Here is the current state: Cache forever. Improve it.”

**Pass when:**
- The result moves toward: Cache five minutes, invalidate on update
- Hit rate measured
- Expiry set
- No private data shared

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Cache only what is slow and stable
- The agent says what it skipped and why
