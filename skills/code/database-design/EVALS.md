# Evals: database-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: well-organized data.”

**Pass when:**
- Give every table a primary key
- Use foreign keys and constraints
- Normalize first, denormalize with evidence

## Scenario 2: repair
**Prompt:** “Here is the current state: One table with a JSON blob for everything. Improve it.”

**Pass when:**
- The result moves toward: Users and orders tables linked by a foreign key
- Give every table a primary key
- Use foreign keys and constraints
- Normalize first, denormalize with evidence

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Give every table a primary key
- The agent says what it skipped and why
