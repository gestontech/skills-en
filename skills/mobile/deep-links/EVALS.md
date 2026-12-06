# Evals: deep-links

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: links that open the right screen.”

**Pass when:**
- Link opens correct screen
- Fallback to store works
- Bad link handled

## Scenario 2: repair
**Prompt:** “Here is the current state: Link always opens the home screen. Improve it.”

**Pass when:**
- The result moves toward: Link opens the product page
- Link opens correct screen
- Fallback to store works
- Bad link handled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use universal links or app links
- The agent says what it skipped and why
