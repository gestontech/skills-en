# Evals: color-palette

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build a coherent palette.”

**Pass when:**
- Contrast checked
- Five colors at most
- Variables used everywhere

## Scenario 2: repair
**Prompt:** “Here is the current state: Five bright colors at once. Improve it.”

**Pass when:**
- The result moves toward: One blue accent, grays, white
- Contrast checked
- Five colors at most
- Variables used everywhere

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One accent, one background, one text color, one border gray
- The agent says what it skipped and why
