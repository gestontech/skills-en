# Evals: list-virtualization

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: render long lists fast.”

**Pass when:**
- Render only the visible rows
- Keep row height predictable
- Avoid heavy work in row components

## Scenario 2: repair
**Prompt:** “Here is the current state: Render 20,000 rows in the DOM. Improve it.”

**Pass when:**
- The result moves toward: Render the visible 30 rows with a virtual list
- Render only the visible rows
- Keep row height predictable
- Avoid heavy work in row components

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Render only the visible rows
- The agent says what it skipped and why
