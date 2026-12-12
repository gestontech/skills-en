# Evals: migrations

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: change the database safely.”

**Pass when:**
- Write every schema change as a versioned migration
- Make it reversible or document why not
- Run it on a copy of production first

## Scenario 2: repair
**Prompt:** “Here is the current state: Edit the production database by hand. Improve it.”

**Pass when:**
- The result moves toward: Add a nullable column, backfill, then add the constraint
- Write every schema change as a versioned migration
- Make it reversible or document why not
- Run it on a copy of production first

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write every schema change as a versioned migration
- The agent says what it skipped and why
