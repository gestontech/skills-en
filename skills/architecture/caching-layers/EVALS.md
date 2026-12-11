# Evals: caching-layers

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: layer caches deliberately.”

**Pass when:**
- Hit rates measured
- Invalidation defined
- Errors not cached

## Scenario 2: repair
**Prompt:** “Here is the current state: Cache everywhere with no plan. Improve it.”

**Pass when:**
- The result moves toward: One clear strategy
- Hit rates measured
- Invalidation defined
- Errors not cached

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Cache at the right level: client, CDN, app, database
- The agent says what it skipped and why
