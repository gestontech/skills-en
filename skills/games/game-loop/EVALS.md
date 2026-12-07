# Evals: game-loop

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build a reliable game loop.”

**Pass when:**
- Same behavior at 30 and 120 fps
- No spiral of death
- Input responsive

## Scenario 2: repair
**Prompt:** “Here is the current state: Movement tied to frame rate. Improve it.”

**Pass when:**
- The result moves toward: Move by speed times delta time
- Same behavior at 30 and 120 fps
- No spiral of death
- Input responsive

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Separate update from rendering
- The agent says what it skipped and why
