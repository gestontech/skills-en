# Evals: haskell-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep haskell consistent.”

**Pass when:**
- Format enforced
- HLint clean
- Warnings fixed

## Scenario 2: repair
**Prompt:** “Here is the current state: Mixed formatting. Improve it.”

**Pass when:**
- The result moves toward: Ormolu
- Format enforced
- HLint clean
- Warnings fixed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use HLint
- The agent says what it skipped and why
