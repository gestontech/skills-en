# Evals: technical-seo-audit

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: fix crawling and indexing problems.”

**Pass when:**
- No broken internal links
- Canonicals correct
- Sitemap submitted

## Scenario 2: repair
**Prompt:** “Here is the current state: Duplicate pages on many URLs. Improve it.”

**Pass when:**
- The result moves toward: Canonical tags
- No broken internal links
- Canonicals correct
- Sitemap submitted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check crawl errors and status codes
- The agent says what it skipped and why
