# Evals: solidity-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a smart contract project.”

**Pass when:**
- Compiler pinned
- Build reproducible
- Functions documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Floating compiler version. Improve it.”

**Pass when:**
- The result moves toward: Exact pragma
- Compiler pinned
- Build reproducible
- Functions documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Foundry or Hardhat
- The agent says what it skipped and why
