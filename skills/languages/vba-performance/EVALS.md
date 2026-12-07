# Evals: vba-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up vba.”

**Pass when:**
- Settings restored
- Arrays used
- Run time measured

## Scenario 2: repair
**Prompt:** “Here is the current state: Loop over every cell. Improve it.”

**Pass when:**
- The result moves toward: Process an array
- Settings restored
- Arrays used
- Run time measured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Turn off screen updating during runs
- The agent says what it skipped and why
