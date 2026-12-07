# Evals: solidity-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect contracts and funds.”

**Pass when:**
- Access control tested
- Audit done
- Emergency plan written

## Scenario 2: repair
**Prompt:** “Here is the current state: Deploy unaudited contracts with user funds. Improve it.”

**Pass when:**
- The result moves toward: Audit first
- Access control tested
- Audit done
- Emergency plan written

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Enforce access control
- The agent says what it skipped and why
