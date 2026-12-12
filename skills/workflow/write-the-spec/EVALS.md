# Evals: write-the-spec

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: turn a conversation into a one-page project spec (SPEC.md).”

**Pass when:**
- Start from the interview answers
- Describe the problem, users and success in one page
- List what is out of scope

## Scenario 2: repair
**Prompt:** “Here is the current state: Start coding from a vague idea. Improve it.”

**Pass when:**
- The result moves toward: SPEC.md: problem, users, must-haves, out of scope
- Start from the interview answers
- Describe the problem, users and success in one page
- List what is out of scope

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Start from the interview answers
- The agent says what it skipped and why
