# Evals: catalog-structure

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: organize products.”

**Pass when:**
- Filters useful
- Names consistent
- No duplicate SKUs

## Scenario 2: repair
**Prompt:** “Here is the current state: Free-form product names. Improve it.”

**Pass when:**
- The result moves toward: Naming convention
- Filters useful
- Names consistent
- No duplicate SKUs

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Clear categories and filters
- The agent says what it skipped and why
