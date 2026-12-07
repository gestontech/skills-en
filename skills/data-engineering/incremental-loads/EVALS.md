# Evals: incremental-loads

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: load only what changed.”

**Pass when:**
- Marker reliable
- Deletes handled
- Totals match

## Scenario 2: repair
**Prompt:** “Here is the current state: Reload everything every night. Improve it.”

**Pass when:**
- The result moves toward: Load changes since the last run
- Marker reliable
- Deletes handled
- Totals match

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a reliable change marker
- The agent says what it skipped and why
