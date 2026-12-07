# Evals: app-size-reduction

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep downloads small.”

**Pass when:**
- Size tracked
- Unused removed
- Assets compressed

## Scenario 2: repair
**Prompt:** “Here is the current state: Ship uncompressed assets. Improve it.”

**Pass when:**
- The result moves toward: Optimized bundles
- Size tracked
- Unused removed
- Assets compressed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Compress assets
- The agent says what it skipped and why
