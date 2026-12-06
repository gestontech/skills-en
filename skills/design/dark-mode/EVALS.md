# Evals: dark-mode

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: ship a clean dark mode.”

**Pass when:**
- Contrast checked in dark
- No glaring images
- Automatic switch

## Scenario 2: repair
**Prompt:** “Here is the current state: Black text on a dark background. Improve it.”

**Pass when:**
- The result moves toward: Light text on dark gray
- Contrast checked in dark
- No glaring images
- Automatic switch

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Follow the system setting
- The agent says what it skipped and why
