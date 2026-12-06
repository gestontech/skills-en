# Evals: date-number-formats

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: format dates and numbers right.”

**Pass when:**
- UTC in storage
- Locale shown correctly
- Currency symbol right

## Scenario 2: repair
**Prompt:** “Here is the current state: Build dates by string concatenation. Improve it.”

**Pass when:**
- The result moves toward: Intl formatter
- UTC in storage
- Locale shown correctly
- Currency symbol right

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the locale formatter
- The agent says what it skipped and why
