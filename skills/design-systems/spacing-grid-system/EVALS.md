# Evals: spacing-grid-system

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: define layout rules.”

**Pass when:**
- Choose a base unit and a scale
- Define column grids and gutters
- Name spacing tokens

## Scenario 2: repair
**Prompt:** “Here is the current state: Margins set to arbitrary pixel values. Improve it.”

**Pass when:**
- The result moves toward: space-2, space-4 and space-8 tokens
- Choose a base unit and a scale
- Define column grids and gutters
- Name spacing tokens

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Choose a base unit and a scale
- The agent says what it skipped and why
