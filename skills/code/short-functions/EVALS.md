# Evals: short-functions

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: simple functions.”

**Pass when:**
- Make each function do one thing
- Keep it short enough to read without scrolling
- Limit arguments to three or fewer

## Scenario 2: repair
**Prompt:** “Here is the current state: A 400-line function with ten arguments. Improve it.”

**Pass when:**
- The result moves toward: Five small functions with clear names
- Make each function do one thing
- Keep it short enough to read without scrolling
- Limit arguments to three or fewer

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Make each function do one thing
- The agent says what it skipped and why
