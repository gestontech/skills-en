# Evals: spacing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: space and align elements.”

**Pass when:**
- Nothing touches the edge
- Even gaps
- Visible groups

## Scenario 2: repair
**Prompt:** “Here is the current state: Blocks stuck together with random margins. Improve it.”

**Pass when:**
- The result moves toward: 16 and 24 px gaps, clear groups
- Nothing touches the edge
- Even gaps
- Visible groups

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Fixed scale 4, 8, 16, 24, 32, 48
- The agent says what it skipped and why
