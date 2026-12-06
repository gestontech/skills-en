# Evals: csv-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle csv files without bugs.”

**Pass when:**
- Accents preserved
- Header check passes
- Large file tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Split lines on commas. Improve it.”

**Pass when:**
- The result moves toward: Use a real CSV parser
- Accents preserved
- Header check passes
- Large file tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Declare encoding as UTF-8
- The agent says what it skipped and why
