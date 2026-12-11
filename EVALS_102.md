# Evals: seo-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: search engine basics.”

**Pass when:**
- Title and description present
- Images have alt text
- Sitemap exists

## Scenario 2: repair
**Prompt:** “Here is the current state: URL /p?id=48. Improve it.”

**Pass when:**
- The result moves toward: URL /guides/monthly-budget
- Title and description present
- Images have alt text
- Sitemap exists

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Unique title tag of 60 characters
- The agent says what it skipped and why
