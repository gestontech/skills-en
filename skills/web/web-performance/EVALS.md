# Evals: web-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a fast website.”

**Pass when:**
- Compress and size images properly
- Defer scripts that are not critical
- Cache static files for a long time

## Scenario 2: repair
**Prompt:** “Here is the current state: A 4 MB hero image and render-blocking scripts. Improve it.”

**Pass when:**
- The result moves toward: A 150 KB hero in WebP, deferred scripts
- Compress and size images properly
- Defer scripts that are not critical
- Cache static files for a long time

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Compress and size images properly
- The agent says what it skipped and why
