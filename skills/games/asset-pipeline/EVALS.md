# Evals: asset-pipeline

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep assets organized.”

**Pass when:**
- Use clear folder and naming rules
- Automate import and compression
- Keep source files separate from built assets

## Scenario 2: repair
**Prompt:** “Here is the current state: Final_final2.png scattered across folders. Improve it.”

**Pass when:**
- The result moves toward: textures/hero_idle_01.png with an automated import
- Use clear folder and naming rules
- Automate import and compression
- Keep source files separate from built assets

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use clear folder and naming rules
- The agent says what it skipped and why
