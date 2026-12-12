# Evals: small-commits

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a clean history.”

**Pass when:**
- Commit one logical change at a time
- Write the message in the imperative
- Keep tests passing in every commit

## Scenario 2: repair
**Prompt:** “Here is the current state: One commit named updates with 60 files. Improve it.”

**Pass when:**
- The result moves toward: Add pagination to users list, one focused commit
- Commit one logical change at a time
- Write the message in the imperative
- Keep tests passing in every commit

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Commit one logical change at a time
- The agent says what it skipped and why
