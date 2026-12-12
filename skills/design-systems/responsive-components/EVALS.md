# Evals: responsive-components

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: components that adapt.”

**Pass when:**
- Design components for their container, not only the screen
- Use fluid sizes and wrapping
- Test at several widths

## Scenario 2: repair
**Prompt:** “Here is the current state: A card that breaks below 400 px. Improve it.”

**Pass when:**
- The result moves toward: A card that reflows within its container
- Design components for their container, not only the screen
- Use fluid sizes and wrapping
- Test at several widths

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Design components for their container, not only the screen
- The agent says what it skipped and why
