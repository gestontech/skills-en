# Evals: product-pages

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: product pages that sell.”

**Pass when:**
- Gallery complete
- Costs shown
- Button above the fold

## Scenario 2: repair
**Prompt:** “Here is the current state: Hidden shipping costs revealed at checkout. Improve it.”

**Pass when:**
- The result moves toward: Shown on the page
- Gallery complete
- Costs shown
- Button above the fold

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Clear photos from several angles
- The agent says what it skipped and why
