# Evals: solidity-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common Solidity security traps.”

**Pass when:**
- Guard against reentrancy and unchecked external calls
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: msg.sender.call{value: x}("") before updating state. Improve it.”

**Pass when:**
- The result moves toward: Update state first, then transfer
- Guard against reentrancy and unchecked external calls
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Guard against reentrancy and unchecked external calls
- The agent says what it skipped and why
