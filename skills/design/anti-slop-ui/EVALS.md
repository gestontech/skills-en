# Evals: anti-slop-ui

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make an interface look professional, not AI-generated.”

**Pass when:**
- Pick one typeface pair and one accent color
- Use real content instead of lorem ipsum
- Remove gradients and shadows that add nothing

## Scenario 2: repair
**Prompt:** “Here is the current state: Purple gradient, glass cards and emoji icons everywhere. Improve it.”

**Pass when:**
- The result moves toward: One accent color, consistent spacing, real copy
- Pick one typeface pair and one accent color
- Use real content instead of lorem ipsum
- Remove gradients and shadows that add nothing

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pick one typeface pair and one accent color
- The agent says what it skipped and why
