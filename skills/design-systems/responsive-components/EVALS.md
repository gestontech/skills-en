# Evals: responsive-components

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: components that adapt.”

**Pass when:**
- Works at 320 px
- Touch targets 44 px
- No overflow

## Scenario 2: repair
**Prompt:** “Here is the current state: Fixed pixel widths. Improve it.”

**Pass when:**
- The result moves toward: Fluid sizing
- Works at 320 px
- Touch targets 44 px
- No overflow

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use container-based sizing
- The agent says what it skipped and why
