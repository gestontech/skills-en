# Evals: cpp-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a c++ project.”

**Pass when:**
- Builds from a clean checkout
- Standard declared
- Warnings enabled

## Scenario 2: repair
**Prompt:** “Here is the current state: Hand-written compiler commands. Improve it.”

**Pass when:**
- The result moves toward: CMake presets
- Builds from a clean checkout
- Standard declared
- Warnings enabled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use CMake with presets
- The agent says what it skipped and why
