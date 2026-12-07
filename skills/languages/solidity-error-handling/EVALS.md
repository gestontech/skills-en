# Evals: solidity-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle failures in contracts.”

**Pass when:**
- Custom errors used
- Order safe
- Return values checked

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignore a failed transfer. Improve it.”

**Pass when:**
- The result moves toward: Revert on failure
- Custom errors used
- Order safe
- Return values checked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use custom errors
- The agent says what it skipped and why
