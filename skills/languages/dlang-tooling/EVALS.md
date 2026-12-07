# Evals: dlang-tooling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep d consistent.”

**Pass when:**
- Format enforced
- Scanner clean
- Selections committed

## Scenario 2: repair
**Prompt:** “Here is the current state: Unlocked dependencies. Improve it.”

**Pass when:**
- The result moves toward: Locked
- Format enforced
- Scanner clean
- Selections committed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use dfmt
- The agent says what it skipped and why
