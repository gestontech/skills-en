# Evals: ruby-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a Ruby project.”

**Pass when:**
- Pin the toolchain with a pinned version in .ruby-version
- Use a gem or Rails app with the standard layout
- Provide one command to install, build and run

## Scenario 2: repair
**Prompt:** “Here is the current state: Setup steps that exist only in one person’s head. Improve it.”

**Pass when:**
- The result moves toward: A pinned version in .ruby-version and a single setup command
- Pin the toolchain with a pinned version in .ruby-version
- Use a gem or Rails app with the standard layout
- Provide one command to install, build and run

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin the toolchain with a pinned version in .ruby-version
- The agent says what it skipped and why
