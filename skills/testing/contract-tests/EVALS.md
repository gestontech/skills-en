# Evals: contract-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect service boundaries.”

**Pass when:**
- Contract stored
- Both sides verified
- Breaking change flagged

## Scenario 2: repair
**Prompt:** “Here is the current state: Find out in production that a field vanished. Improve it.”

**Pass when:**
- The result moves toward: Build fails when the contract changes
- Contract stored
- Both sides verified
- Breaking change flagged

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define the contract in a file
- The agent says what it skipped and why
