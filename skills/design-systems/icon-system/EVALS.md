# Evals: icon-system

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run a consistent icon set.”

**Pass when:**
- Use one grid and one stroke width
- Name icons by meaning
- Ship them as optimized components

## Scenario 2: repair
**Prompt:** “Here is the current state: Icons copied from five different packs. Improve it.”

**Pass when:**
- The result moves toward: One set drawn on a 24 px grid
- Use one grid and one stroke width
- Name icons by meaning
- Ship them as optimized components

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use one grid and one stroke width
- The agent says what it skipped and why
