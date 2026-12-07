# Evals: lazy-loading

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: load only what is needed.”

**Pass when:**
- Initial load small
- Placeholders prevent jumps
- Heavy parts deferred

## Scenario 2: repair
**Prompt:** “Here is the current state: Load everything at startup. Improve it.”

**Pass when:**
- The result moves toward: Load the chart when it appears
- Initial load small
- Placeholders prevent jumps
- Heavy parts deferred

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Defer offscreen content
- The agent says what it skipped and why
