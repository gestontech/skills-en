# Evals: terraform-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up terraform safely.”

**Pass when:**
- State locked
- Versions pinned
- Environments separate

## Scenario 2: repair
**Prompt:** “Here is the current state: Local state on a laptop. Improve it.”

**Pass when:**
- The result moves toward: Remote locked state
- State locked
- Versions pinned
- Environments separate

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use remote state with locking
- The agent says what it skipped and why
