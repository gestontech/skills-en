# Evals: lua-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a lua project.”

**Pass when:**
- Version pinned
- Modules local
- Environment documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Everything in globals. Improve it.”

**Pass when:**
- The result moves toward: Local modules
- Version pinned
- Modules local
- Environment documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin the Lua or LuaJIT version
- The agent says what it skipped and why
