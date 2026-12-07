# Evals: tablet-layouts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use large screens well.”

**Pass when:**
- Layout adapts
- Rotation works
- No stretched phone UI

## Scenario 2: repair
**Prompt:** “Here is the current state: Stretched phone layout. Improve it.”

**Pass when:**
- The result moves toward: Two-pane layout
- Layout adapts
- Rotation works
- No stretched phone UI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Adapt to width classes
- The agent says what it skipped and why
