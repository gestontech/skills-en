# Evals: objc-tooling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep objective-c consistent.”

**Pass when:**
- Analyzer clean
- Format enforced
- Versions pinned

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignore analyzer warnings. Improve it.”

**Pass when:**
- The result moves toward: Analyzer in CI
- Analyzer clean
- Format enforced
- Versions pinned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use clang-format
- The agent says what it skipped and why
