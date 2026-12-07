# Evals: rust-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a rust project.”

**Pass when:**
- Toolchain pinned
- Workspace tidy
- Features documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Different compilers per machine. Improve it.”

**Pass when:**
- The result moves toward: Pinned toolchain
- Toolchain pinned
- Workspace tidy
- Features documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a cargo workspace for several crates
- The agent says what it skipped and why
