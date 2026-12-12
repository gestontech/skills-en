# Evals: spacing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: space and align elements.”

**Pass when:**
- Pick a base unit such as 4 or 8 px
- Use multiples of it everywhere
- Group related items closer than unrelated ones

## Scenario 2: repair
**Prompt:** “Here is the current state: Random gaps of 13, 17 and 22 px. Improve it.”

**Pass when:**
- The result moves toward: Spacing steps of 4, 8, 16 and 24 px
- Pick a base unit such as 4 or 8 px
- Use multiples of it everywhere
- Group related items closer than unrelated ones

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pick a base unit such as 4 or 8 px
- The agent says what it skipped and why
