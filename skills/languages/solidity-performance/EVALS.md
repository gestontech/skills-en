# Evals: solidity-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: reduce gas costs.”

**Pass when:**
- Gas reports reviewed
- Loops bounded
- Storage minimal

## Scenario 2: repair
**Prompt:** “Here is the current state: Loop over an array that grows forever. Improve it.”

**Pass when:**
- The result moves toward: Bounded batches
- Gas reports reviewed
- Loops bounded
- Storage minimal

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pack storage variables
- The agent says what it skipped and why
