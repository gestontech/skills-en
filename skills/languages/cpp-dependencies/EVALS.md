# Evals: cpp-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage c++ dependencies.”

**Pass when:**
- Versions pinned
- Build options recorded
- Dependencies reproducible

## Scenario 2: repair
**Prompt:** “Here is the current state: Copy headers from the internet. Improve it.”

**Pass when:**
- The result moves toward: Pinned package manager entry
- Versions pinned
- Build options recorded
- Dependencies reproducible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a package manager such as vcpkg or Conan
- The agent says what it skipped and why
