# Evals: app-updates

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: updates without breakage.”

**Pass when:**
- Data preserved
- Release notes written
- Upgrade install tested

## Scenario 2: repair
**Prompt:** “Here is the current state: “Bug fixes”. Improve it.”

**Pass when:**
- The result moves toward: “New: search by color”
- Data preserved
- Release notes written
- Upgrade install tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Clear version number
- The agent says what it skipped and why
