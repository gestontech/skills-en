# Evals: landing-page

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: landing page with a single goal.”

**Pass when:**
- One exit link only
- Benefit clear in 5 seconds
- Button repeated

## Scenario 2: repair
**Prompt:** “Here is the current state: Three different buttons. Improve it.”

**Pass when:**
- The result moves toward: One “Try it free” button
- One exit link only
- Benefit clear in 5 seconds
- Button repeated

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One goal and one button
- The agent says what it skipped and why
