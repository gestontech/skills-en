# Evals: data-archiving

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: archive old data.”

**Pass when:**
- Policy written
- Restore tested
- Costs reduced

## Scenario 2: repair
**Prompt:** “Here is the current state: Keep everything in the hot database. Improve it.”

**Pass when:**
- The result moves toward: Tiered storage
- Policy written
- Restore tested
- Costs reduced

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define retention by data type
- The agent says what it skipped and why
