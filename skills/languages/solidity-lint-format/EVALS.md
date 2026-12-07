# Evals: solidity-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep solidity consistent.”

**Pass when:**
- Format enforced
- Static analysis clean
- Findings triaged

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignore analyzer output. Improve it.”

**Pass when:**
- The result moves toward: Fix the findings
- Format enforced
- Static analysis clean
- Findings triaged

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use forge fmt or Prettier Solidity
- The agent says what it skipped and why
