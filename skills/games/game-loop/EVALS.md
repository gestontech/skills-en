# Evals: game-loop

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build a reliable game loop.”

**Pass when:**
- Separate update from rendering
- Use a fixed time step for logic
- Avoid work that varies per frame

## Scenario 2: repair
**Prompt:** “Here is the current state: Move objects by frame count. Improve it.”

**Pass when:**
- The result moves toward: Fixed 60 updates per second with delta-time rendering
- Separate update from rendering
- Use a fixed time step for logic
- Avoid work that varies per frame

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Separate update from rendering
- The agent says what it skipped and why
