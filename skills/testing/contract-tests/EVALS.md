# Evals: contract-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect service boundaries.”

**Pass when:**
- Define the contract between provider and consumer
- Test both sides against it
- Run the tests in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Break a downstream service without noticing. Improve it.”

**Pass when:**
- The result moves toward: Consumer contract verified on every provider build
- Define the contract between provider and consumer
- Test both sides against it
- Run the tests in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define the contract between provider and consumer
- The agent says what it skipped and why
