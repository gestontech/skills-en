# Evals: lua-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep lua consistent.”

**Pass when:**
- Luacheck clean
- Format enforced
- No stray globals

## Scenario 2: repair
**Prompt:** “Here is the current state: Typos that create globals. Improve it.”

**Pass when:**
- The result moves toward: Luacheck
- Luacheck clean
- Format enforced
- No stray globals

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use luacheck
- The agent says what it skipped and why
