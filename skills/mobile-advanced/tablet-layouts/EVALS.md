# Evals: tablet-layouts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use large screens well.”

**Pass when:**
- Use adaptive layouts and breakpoints
- Use space for two panes
- Support landscape and split screen

## Scenario 2: repair
**Prompt:** “Here is the current state: A stretched phone layout on a tablet. Improve it.”

**Pass when:**
- The result moves toward: List and detail side by side
- Use adaptive layouts and breakpoints
- Use space for two panes
- Support landscape and split screen

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use adaptive layouts and breakpoints
- The agent says what it skipped and why
