# Evals: data-cleaning

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: clean data safely.”

**Pass when:**
- Keep the raw data untouched
- Write cleaning steps as code
- Check counts before and after each step

## Scenario 2: repair
**Prompt:** “Here is the current state: Fix cells by hand in the original sheet. Improve it.”

**Pass when:**
- The result moves toward: Script from raw to clean with row counts logged
- Keep the raw data untouched
- Write cleaning steps as code
- Check counts before and after each step

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep the raw data untouched
- The agent says what it skipped and why
