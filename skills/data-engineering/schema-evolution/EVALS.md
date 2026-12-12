# Evals: schema-evolution

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: change schemas without breaking readers.”

**Pass when:**
- Make changes backward compatible
- Add optional fields instead of changing types
- Version schemas

## Scenario 2: repair
**Prompt:** “Here is the current state: Rename a column and break every consumer. Improve it.”

**Pass when:**
- The result moves toward: Add a nullable column and deprecate the old one
- Make changes backward compatible
- Add optional fields instead of changing types
- Version schemas

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Make changes backward compatible
- The agent says what it skipped and why
