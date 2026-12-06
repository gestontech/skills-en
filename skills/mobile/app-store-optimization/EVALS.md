# Evals: app-store-optimization

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: be found in the stores.”

**Pass when:**
- Keywords researched
- Rating prompt timed well
- Reviews answered

## Scenario 2: repair
**Prompt:** “Here is the current state: Ask for a rating at first launch. Improve it.”

**Pass when:**
- The result moves toward: Ask after the third success
- Keywords researched
- Rating prompt timed well
- Reviews answered

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keyword in title and subtitle
- The agent says what it skipped and why
