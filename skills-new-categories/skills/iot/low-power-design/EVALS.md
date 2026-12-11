# Evals: low-power-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make batteries last.”

**Pass when:**
- Sleep current measured
- Radio use minimized
- Battery life estimated

## Scenario 2: repair
**Prompt:** “Here is the current state: Poll sensors every second. Improve it.”

**Pass when:**
- The result moves toward: Wake on events
- Sleep current measured
- Radio use minimized
- Battery life estimated

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Sleep as much as possible
- The agent says what it skipped and why
