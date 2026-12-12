# Evals: powershell-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a PowerShell project.”

**Pass when:**
- Pin the toolchain with a pinned PowerShell version in the script requirements
- Use a module with public and private functions
- Provide one command to install, build and run

## Scenario 2: repair
**Prompt:** “Here is the current state: Setup steps that exist only in one person’s head. Improve it.”

**Pass when:**
- The result moves toward: A pinned PowerShell version in the script requirements and a single setup command
- Pin the toolchain with a pinned PowerShell version in the script requirements
- Use a module with public and private functions
- Provide one command to install, build and run

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin the toolchain with a pinned PowerShell version in the script requirements
- The agent says what it skipped and why
