# Evals: solidity-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle ordering and reentrancy.”

**Pass when:**
- Reentrancy guarded
- Ordering assumptions listed
- Timing limited

## Scenario 2: repair
**Prompt:** “Here is the current state: Trust the order of transactions. Improve it.”

**Pass when:**
- The result moves toward: Design for reordering
- Reentrancy guarded
- Ordering assumptions listed
- Timing limited

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Guard against reentrancy
- The agent says what it skipped and why
