# Evals: sql-transactions

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use transactions and locks well.”

**Pass when:**
- Transactions short
- Lock order consistent
- Deadlock retry exists

## Scenario 2: repair
**Prompt:** “Here is the current state: Hold a transaction open during an API call. Improve it.”

**Pass when:**
- The result moves toward: Commit before slow work
- Transactions short
- Lock order consistent
- Deadlock retry exists

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep transactions short
- The agent says what it skipped and why
