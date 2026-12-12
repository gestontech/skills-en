# Evals: cdn-usage

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: serve content close to users.”

**Pass when:**
- Serve static assets from a CDN
- Set long cache lifetimes with versioned filenames
- Compress text assets

## Scenario 2: repair
**Prompt:** “Here is the current state: All assets served from one distant server. Improve it.”

**Pass when:**
- The result moves toward: Hashed filenames cached for a year on a CDN
- Serve static assets from a CDN
- Set long cache lifetimes with versioned filenames
- Compress text assets

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Serve static assets from a CDN
- The agent says what it skipped and why
