# Evals: sitemap-robots

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: control what gets crawled.”

**Pass when:**
- Publish an XML sitemap with canonical URLs
- Reference it from robots.txt
- Block only what must not be crawled

## Scenario 2: repair
**Prompt:** “Here is the current state: robots.txt that disallows the whole site. Improve it.”

**Pass when:**
- The result moves toward: Sitemap listed in robots.txt, private paths blocked only
- Publish an XML sitemap with canonical URLs
- Reference it from robots.txt
- Block only what must not be crawled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Publish an XML sitemap with canonical URLs
- The agent says what it skipped and why
