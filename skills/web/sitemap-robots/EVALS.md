# Evals: sitemap-robots

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: control what gets crawled.”

**Pass when:**
- Sitemap lists canonical URLs
- Private paths blocked
- No accidental site-wide block

## Scenario 2: repair
**Prompt:** “Here is the current state: Disallow: / left from staging. Improve it.”

**Pass when:**
- The result moves toward: Disallow only /admin
- Sitemap lists canonical URLs
- Private paths blocked
- No accidental site-wide block

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Publish sitemap.xml
- The agent says what it skipped and why
