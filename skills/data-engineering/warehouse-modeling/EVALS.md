# Evals: warehouse-modeling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: model data for analysis.”

**Pass when:**
- Grain stated
- Names consistent
- Tables documented

## Scenario 2: repair
**Prompt:** “Here is the current state: One giant wide table. Improve it.”

**Pass when:**
- The result moves toward: Star schema
- Grain stated
- Names consistent
- Tables documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use facts and dimensions
- The agent says what it skipped and why
