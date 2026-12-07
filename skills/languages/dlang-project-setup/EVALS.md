# Evals: dlang-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a d project.”

**Pass when:**
- Dub config clear
- Compiler pinned
- Modules tidy

## Scenario 2: repair
**Prompt:** “Here is the current state: Mixed compilers. Improve it.”

**Pass when:**
- The result moves toward: One compiler
- Dub config clear
- Compiler pinned
- Modules tidy

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use dub
- The agent says what it skipped and why
