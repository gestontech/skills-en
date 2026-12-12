# Evals: dark-mode

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: ship a clean dark mode.”

**Pass when:**
- Design dark colors separately, do not invert
- Avoid pure black and pure white
- Re-check contrast and shadows

## Scenario 2: repair
**Prompt:** “Here is the current state: Inverted colors with unreadable images. Improve it.”

**Pass when:**
- The result moves toward: Dark gray surfaces, softened text, tested contrast
- Design dark colors separately, do not invert
- Avoid pure black and pure white
- Re-check contrast and shadows

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Design dark colors separately, do not invert
- The agent says what it skipped and why
