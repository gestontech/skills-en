# Evals: app-size-reduction

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep downloads small.”

**Pass when:**
- Measure what takes the space
- Compress and resize assets
- Remove unused code and libraries

## Scenario 2: repair
**Prompt:** “Here is the current state: A 300 MB download for a simple app. Improve it.”

**Pass when:**
- The result moves toward: Slimmed assets and dynamic delivery of optional parts
- Measure what takes the space
- Compress and resize assets
- Remove unused code and libraries

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Measure what takes the space
- The agent says what it skipped and why
