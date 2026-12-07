# Evals: zig-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a zig project.”

**Pass when:**
- Version pinned
- Build scripted
- Dependencies declared

## Scenario 2: repair
**Prompt:** “Here is the current state: Unpinned nightly builds. Improve it.”

**Pass when:**
- The result moves toward: Pinned release
- Version pinned
- Build scripted
- Dependencies declared

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin the compiler version because Zig changes quickly
- The agent says what it skipped and why
