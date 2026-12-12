# Evals: client-caching

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: cache in the browser wisely.”

**Pass when:**
- Use HTTP caching headers
- Cache API data with a clear freshness rule
- Invalidate after changes

## Scenario 2: repair
**Prompt:** “Here is the current state: Refetch the same list on every click. Improve it.”

**Pass when:**
- The result moves toward: Cache for 60 seconds and refresh after an update
- Use HTTP caching headers
- Cache API data with a clear freshness rule
- Invalidate after changes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use HTTP caching headers
- The agent says what it skipped and why
