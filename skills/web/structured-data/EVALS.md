# Evals: structured-data

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: help search engines understand pages.”

**Pass when:**
- Use schema.org types that match the page
- Prefer JSON-LD
- Mark up only what is visible on the page

## Scenario 2: repair
**Prompt:** “Here is the current state: Markup for reviews that do not exist. Improve it.”

**Pass when:**
- The result moves toward: Product JSON-LD matching the visible price and name
- Use schema.org types that match the page
- Prefer JSON-LD
- Mark up only what is visible on the page

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use schema.org types that match the page
- The agent says what it skipped and why
