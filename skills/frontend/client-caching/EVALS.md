# Evals: client-caching

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: cache in the browser wisely.”

**Pass when:**
- Assets hashed
- HTML revalidated
- Old caches cleared

## Scenario 2: repair
**Prompt:** “Here is the current state: Users stuck on an old version. Improve it.”

**Pass when:**
- The result moves toward: Hashed assets and fresh HTML
- Assets hashed
- HTML revalidated
- Old caches cleared

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Cache static assets for a year with hashed names
- The agent says what it skipped and why
