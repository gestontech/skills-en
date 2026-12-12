# Evals: game-feel

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make actions feel good.”

**Pass when:**
- Give instant feedback to every input
- Add small effects such as sound and shake
- Tune timing and easing

## Scenario 2: repair
**Prompt:** “Here is the current state: Pressing jump with no sound or visual response. Improve it.”

**Pass when:**
- The result moves toward: Squash, sound and a dust puff on landing
- Give instant feedback to every input
- Add small effects such as sound and shake
- Tune timing and easing

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Give instant feedback to every input
- The agent says what it skipped and why
