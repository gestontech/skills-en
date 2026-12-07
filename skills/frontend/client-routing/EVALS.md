# Evals: client-routing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: routing that feels solid.”

**Pass when:**
- Deep links work
- Back and forward tested
- Unknown route handled

## Scenario 2: repair
**Prompt:** “Here is the current state: Everything on one URL. Improve it.”

**Pass when:**
- The result moves toward: Shareable URL per view
- Deep links work
- Back and forward tested
- Unknown route handled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Real URLs for real views
- The agent says what it skipped and why
