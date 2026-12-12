# Evals: zig-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a Zig project.”

**Pass when:**
- Pin the toolchain with a pinned Zig version and build.zig.zon
- Use a build.zig project with src
- Provide one command to install, build and run

## Scenario 2: repair
**Prompt:** “Here is the current state: Setup steps that exist only in one person’s head. Improve it.”

**Pass when:**
- The result moves toward: A pinned Zig version and build.zig.zon and a single setup command
- Pin the toolchain with a pinned Zig version and build.zig.zon
- Use a build.zig project with src
- Provide one command to install, build and run

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin the toolchain with a pinned Zig version and build.zig.zon
- The agent says what it skipped and why
