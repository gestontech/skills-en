# Evals: wallpaper-4k-app

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a polished 4k wallpaper app.”

**Pass when:**
- Smooth grid with 60 images
- No blurry image
- Credits displayed

## Scenario 2: repair
**Prompt:** “Here is the current state: Grid of heavy images. Improve it.”

**Pass when:**
- The result moves toward: Light thumbnails and 4K on tap
- Smooth grid with 60 images
- No blurry image
- Credits displayed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: True 4K at 3840 by 2160 plus a light grid version
- The agent says what it skipped and why
