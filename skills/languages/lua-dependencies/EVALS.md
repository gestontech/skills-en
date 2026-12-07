# Evals: lua-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage lua dependencies.”

**Pass when:**
- Versions pinned
- Lock committed
- Licenses noted

## Scenario 2: repair
**Prompt:** “Here is the current state: Copy code from a forum. Improve it.”

**Pass when:**
- The result moves toward: Pinned rock
- Versions pinned
- Lock committed
- Licenses noted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin rock versions
- The agent says what it skipped and why
