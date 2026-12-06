# Evals: data-cleaning

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: clean data safely.”

**Pass when:**
- Raw copy kept
- Row counts reconciled
- Rules documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Edit the original spreadsheet. Improve it.”

**Pass when:**
- The result moves toward: Script that writes a new file
- Raw copy kept
- Row counts reconciled
- Rules documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep the raw file untouched
- The agent says what it skipped and why
