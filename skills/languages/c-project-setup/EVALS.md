# Evals: c-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a c project.”

**Pass when:**
- Builds clean
- Standard fixed
- Warnings enabled

## Scenario 2: repair
**Prompt:** “Here is the current state: Dozens of untracked build scripts. Improve it.”

**Pass when:**
- The result moves toward: One build file
- Builds clean
- Standard fixed
- Warnings enabled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use CMake or a clear Makefile
- The agent says what it skipped and why
