# Evals: schema-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: design a schema that lasts.”

**Pass when:**
- Constraints defined
- Money type safe
- Timestamps present

## Scenario 2: repair
**Prompt:** “Here is the current state: Prices as floating point. Improve it.”

**Pass when:**
- The result moves toward: Cents as integers
- Constraints defined
- Money type safe
- Timestamps present

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Name tables and columns consistently
- The agent says what it skipped and why
