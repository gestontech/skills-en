# Evals: database-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: well-organized data.”

**Pass when:**
- Indexes present
- Backup tested
- Relations clear

## Scenario 2: repair
**Prompt:** “Here is the current state: Everything in one table. Improve it.”

**Pass when:**
- The result moves toward: Tables linked by keys
- Indexes present
- Backup tested
- Relations clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One primary key per table
- The agent says what it skipped and why
