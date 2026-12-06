# Evals: structured-data

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: help search engines understand pages.”

**Pass when:**
- Passes the rich results test
- Data matches the page
- No invented ratings

## Scenario 2: repair
**Prompt:** “Here is the current state: Fake review stars. Improve it.”

**Pass when:**
- The result moves toward: Real Product markup with price
- Passes the rich results test
- Data matches the page
- No invented ratings

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use JSON-LD
- The agent says what it skipped and why
