# Evals: data-retention

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep data only as long as needed.”

**Pass when:**
- Periods defined
- Deletion automated
- Policy written

## Scenario 2: repair
**Prompt:** “Here is the current state: Keep everything forever. Improve it.”

**Pass when:**
- The result moves toward: Delete inactive accounts after a set time
- Periods defined
- Deletion automated
- Policy written

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define a retention period per data type
- The agent says what it skipped and why
