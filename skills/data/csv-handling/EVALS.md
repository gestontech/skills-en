# Evals: csv-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle CSV files without bugs.”

**Pass when:**
- Use a real CSV parser, not split on commas
- Set the encoding and delimiter explicitly
- Validate the header and each row

## Scenario 2: repair
**Prompt:** “Here is the current state: line.split(",") on every row. Improve it.”

**Pass when:**
- The result moves toward: Parse with a library and list the invalid rows
- Use a real CSV parser, not split on commas
- Set the encoding and delimiter explicitly
- Validate the header and each row

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a real CSV parser, not split on commas
- The agent says what it skipped and why
