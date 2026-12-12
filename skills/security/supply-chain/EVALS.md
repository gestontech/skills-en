# Evals: supply-chain

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: defend the build pipeline.”

**Pass when:**
- Pin and verify build dependencies
- Sign and verify artifacts
- Protect CI credentials and branches

## Scenario 2: repair
**Prompt:** “Here is the current state: Run an install script from an unknown package. Improve it.”

**Pass when:**
- The result moves toward: Pinned actions by hash and signed releases
- Pin and verify build dependencies
- Sign and verify artifacts
- Protect CI credentials and branches

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin and verify build dependencies
- The agent says what it skipped and why
