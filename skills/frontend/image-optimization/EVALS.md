# Evals: image-optimization

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: ship light images.”

**Pass when:**
- Serve modern formats like WebP or AVIF
- Size images to their display size
- Lazy load below the fold

## Scenario 2: repair
**Prompt:** “Here is the current state: A 5 MB photo scaled down in CSS. Improve it.”

**Pass when:**
- The result moves toward: A responsive 80 KB image with set dimensions
- Serve modern formats like WebP or AVIF
- Size images to their display size
- Lazy load below the fold

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Serve modern formats like WebP or AVIF
- The agent says what it skipped and why
