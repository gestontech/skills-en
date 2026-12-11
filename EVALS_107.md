# Evals: media-gallery-app

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build a fast image-heavy app.”

**Pass when:**
- Grid stays smooth with 60 items
- No blurry thumbnail
- Credits displayed

## Scenario 2: repair
**Prompt:** “Here is the current state: Grid of full-size images. Improve it.”

**Pass when:**
- The result moves toward: Light thumbnails and the full image on tap
- Grid stays smooth with 60 items
- No blurry thumbnail
- Credits displayed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Serve small thumbnails in lists and full images on tap
- The agent says what it skipped and why
