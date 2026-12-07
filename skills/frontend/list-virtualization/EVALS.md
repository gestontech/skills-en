# Evals: list-virtualization

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: render long lists fast.”

**Pass when:**
- 10,000 rows scroll smoothly
- Keys stable
- Memory flat

## Scenario 2: repair
**Prompt:** “Here is the current state: Render every row. Improve it.”

**Pass when:**
- The result moves toward: Render the visible window
- 10,000 rows scroll smoothly
- Keys stable
- Memory flat

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Render only visible rows
- The agent says what it skipped and why
