# Evals: date-number-formats

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: format dates and numbers right.”

**Pass when:**
- Use locale-aware formatting functions
- Store dates in UTC and ISO 8601
- Show times in the user time zone

## Scenario 2: repair
**Prompt:** “Here is the current state: Show 03/04/2026 to everyone. Improve it.”

**Pass when:**
- The result moves toward: Format the date with the user locale
- Use locale-aware formatting functions
- Store dates in UTC and ISO 8601
- Show times in the user time zone

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use locale-aware formatting functions
- The agent says what it skipped and why
