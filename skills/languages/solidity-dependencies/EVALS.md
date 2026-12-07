# Evals: solidity-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use audited libraries.”

**Pass when:**
- Libraries audited
- Versions pinned
- Changes reviewed

## Scenario 2: repair
**Prompt:** “Here is the current state: Copy a contract from a forum. Improve it.”

**Pass when:**
- The result moves toward: Import an audited library
- Libraries audited
- Versions pinned
- Changes reviewed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Prefer well-audited libraries such as OpenZeppelin
- The agent says what it skipped and why
