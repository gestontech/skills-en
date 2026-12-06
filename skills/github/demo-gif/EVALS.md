# Evals: demo-gif

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a visual demo.”

**Pass when:**
- GIF is smooth
- Weight respected
- Scenario clear

## Scenario 2: repair
**Prompt:** “Here is the current state: A 5-minute video. Improve it.”

**Pass when:**
- The result moves toward: A 10-second GIF
- GIF is smooth
- Weight respected
- Scenario clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: 10-second GIF
- The agent says what it skipped and why
