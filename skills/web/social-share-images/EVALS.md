# Evals: social-share-images

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: links that look good when shared.”

**Pass when:**
- Set Open Graph and Twitter card tags
- Use an image of 1200 by 630 px
- Write a title and description for sharing

## Scenario 2: repair
**Prompt:** “Here is the current state: A shared link with no image and a raw URL title. Improve it.”

**Pass when:**
- The result moves toward: og:image at 1200 by 630 and a clear og:title
- Set Open Graph and Twitter card tags
- Use an image of 1200 by 630 px
- Write a title and description for sharing

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Set Open Graph and Twitter card tags
- The agent says what it skipped and why
