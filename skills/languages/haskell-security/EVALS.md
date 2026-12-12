# Evals: haskell-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common Haskell security traps.”

**Pass when:**
- Avoid unsafePerformIO and validate input at the edge
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: unsafePerformIO (readFile path). Improve it.”

**Pass when:**
- The result moves toward: a pure parser returning Either
- Avoid unsafePerformIO and validate input at the edge
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Avoid unsafePerformIO and validate input at the edge
- The agent says what it skipped and why
