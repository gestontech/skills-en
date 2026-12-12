# Evals: aria-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use ARIA only when needed.”

**Pass when:**
- Use native HTML elements first
- Add ARIA only to fill a real gap
- Keep roles, states and names accurate

## Scenario 2: repair
**Prompt:** “Here is the current state: A div with role button and no keyboard support. Improve it.”

**Pass when:**
- The result moves toward: A real button element
- Use native HTML elements first
- Add ARIA only to fill a real gap
- Keep roles, states and names accurate

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use native HTML elements first
- The agent says what it skipped and why
