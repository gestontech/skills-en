# Evals: rust-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage rust dependencies.”

**Pass when:**
- Lock file committed
- Audit passes
- Features minimal

## Scenario 2: repair
**Prompt:** “Here is the current state: Default features everywhere. Improve it.”

**Pass when:**
- The result moves toward: Disable unused features
- Lock file committed
- Audit passes
- Features minimal

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Commit Cargo.lock for binaries
- The agent says what it skipped and why
