# Evals: motion

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: animation with purpose.”

**Pass when:**
- Animate to explain change, not to decorate
- Keep durations between 150 and 300 ms
- Respect the reduced motion setting

## Scenario 2: repair
**Prompt:** “Here is the current state: Three-second bouncing logo on every load. Improve it.”

**Pass when:**
- The result moves toward: A short fade when a panel opens, off if reduced motion is set
- Animate to explain change, not to decorate
- Keep durations between 150 and 300 ms
- Respect the reduced motion setting

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Animate to explain change, not to decorate
- The agent says what it skipped and why
