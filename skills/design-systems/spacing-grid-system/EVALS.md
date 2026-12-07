# Evals: spacing-grid-system

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: define layout rules.”

**Pass when:**
- Grid documented
- Breakpoints defined
- Spacing from tokens

## Scenario 2: repair
**Prompt:** “Here is the current state: Pixel values per screen. Improve it.”

**Pass when:**
- The result moves toward: Spacing tokens
- Grid documented
- Breakpoints defined
- Spacing from tokens

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Base everything on a 4 or 8 point grid
- The agent says what it skipped and why
