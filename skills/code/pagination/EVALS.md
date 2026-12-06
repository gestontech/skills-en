# Evals: pagination

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: page through big lists.”

**Pass when:**
- Large list tested
- Cap enforced
- No duplicate rows between pages

## Scenario 2: repair
**Prompt:** “Here is the current state: Return all 50,000 rows. Improve it.”

**Pass when:**
- The result moves toward: Return 50 rows with a cursor
- Large list tested
- Cap enforced
- No duplicate rows between pages

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use cursor pagination for growing data
- The agent says what it skipped and why
