# Evals: mobile-accessibility

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: accessible mobile apps.”

**Pass when:**
- Support screen readers with labels and order
- Keep touch targets at least 44 points
- Support large text sizes

## Scenario 2: repair
**Prompt:** “Here is the current state: Icon buttons with no labels and 24 px targets. Improve it.”

**Pass when:**
- The result moves toward: Labelled buttons, 48 px targets, text that scales
- Support screen readers with labels and order
- Keep touch targets at least 44 points
- Support large text sizes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Support screen readers with labels and order
- The agent says what it skipped and why
