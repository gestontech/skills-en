# Evals: responsive-layout

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: layouts that adapt to every screen.”

**Pass when:**
- No sideways scrolling
- Readable at 360 px
- Images scale

## Scenario 2: repair
**Prompt:** “Here is the current state: Fixed 1200 px width. Improve it.”

**Pass when:**
- The result moves toward: Max-width container with fluid columns
- No sideways scrolling
- Readable at 360 px
- Images scale

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Design mobile first
- The agent says what it skipped and why
