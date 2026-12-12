# Evals: app-startup-time

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: launch fast.”

**Pass when:**
- Measure cold start on a mid-range device
- Defer work that is not needed at launch
- Avoid heavy initialization on the main thread

## Scenario 2: repair
**Prompt:** “Here is the current state: Initialize every SDK before the first frame. Improve it.”

**Pass when:**
- The result moves toward: Lazy initialization and a ready first screen
- Measure cold start on a mid-range device
- Defer work that is not needed at launch
- Avoid heavy initialization on the main thread

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Measure cold start on a mid-range device
- The agent says what it skipped and why
