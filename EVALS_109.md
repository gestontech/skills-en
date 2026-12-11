# Evals: store-screenshots

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: store screenshots that sell.”

**Pass when:**
- Eight consistent screenshots
- Readable text
- Strong first image

## Scenario 2: repair
**Prompt:** “Here is the current state: Raw screenshot. Improve it.”

**Pass when:**
- The result moves toward: Screenshot with the caption “Track every expense in one tap”
- Eight consistent screenshots
- Readable text
- Strong first image

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One idea per screenshot
- The agent says what it skipped and why
