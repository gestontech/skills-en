# Evals: haskell-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage haskell dependencies.”

**Pass when:**
- Versions frozen
- Bounds set
- Snapshot pinned

## Scenario 2: repair
**Prompt:** “Here is the current state: Unbounded dependency versions. Improve it.”

**Pass when:**
- The result moves toward: Bounds and a freeze file
- Versions frozen
- Bounds set
- Snapshot pinned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a freeze file or a Stackage snapshot
- The agent says what it skipped and why
