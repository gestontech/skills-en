# Evals: cdn-usage

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: serve content close to users.”

**Pass when:**
- Cache hit rate checked
- Compression on
- Hashed assets

## Scenario 2: repair
**Prompt:** “Here is the current state: Serve images from the app server. Improve it.”

**Pass when:**
- The result moves toward: Serve through a CDN
- Cache hit rate checked
- Compression on
- Hashed assets

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Put static files on a CDN
- The agent says what it skipped and why
