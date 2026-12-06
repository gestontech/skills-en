# Evals: web-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a fast website.”

**Pass when:**
- Under 1 MB per page
- Smooth scrolling
- Tested on slow network

## Scenario 2: repair
**Prompt:** “Here is the current state: A 6 MB hero image. Improve it.”

**Pass when:**
- The result moves toward: A 150 KB WebP image
- Under 1 MB per page
- Smooth scrolling
- Tested on slow network

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Compress images to WebP or AVIF
- The agent says what it skipped and why
