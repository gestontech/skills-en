# Evals: icon-system

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run a consistent icon set.”

**Pass when:**
- One style
- Names meaningful
- Files small

## Scenario 2: repair
**Prompt:** “Here is the current state: Icons from five libraries. Improve it.”

**Pass when:**
- The result moves toward: One consistent set
- One style
- Names meaningful
- Files small

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Draw on one grid
- The agent says what it skipped and why
