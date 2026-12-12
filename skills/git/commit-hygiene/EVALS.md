# Evals: commit-hygiene

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: commits others can read.”

**Pass when:**
- Write the message in the imperative
- Explain why in the body when it is not obvious
- Keep one logical change per commit

## Scenario 2: repair
**Prompt:** “Here is the current state: fix stuff. Improve it.”

**Pass when:**
- The result moves toward: Add retry to the payment webhook handler
- Write the message in the imperative
- Explain why in the body when it is not obvious
- Keep one logical change per commit

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write the message in the imperative
- The agent says what it skipped and why
