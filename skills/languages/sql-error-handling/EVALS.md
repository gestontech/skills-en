# Evals: sql-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle database failures.”

**Pass when:**
- Constraints present
- Transactions atomic
- Retries bounded

## Scenario 2: repair
**Prompt:** “Here is the current state: Rely on application checks only. Improve it.”

**Pass when:**
- The result moves toward: Database constraints
- Constraints present
- Transactions atomic
- Retries bounded

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define constraints in the database
- The agent says what it skipped and why
