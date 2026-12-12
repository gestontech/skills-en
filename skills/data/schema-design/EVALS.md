# Evals: schema-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: design a schema that lasts.”

**Pass when:**
- Model entities and relationships first
- Choose clear names and types
- Add constraints and keys

## Scenario 2: repair
**Prompt:** “Here is the current state: One wide table with columns that mean different things. Improve it.”

**Pass when:**
- The result moves toward: Separate customers and orders tables with keys
- Model entities and relationships first
- Choose clear names and types
- Add constraints and keys

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Model entities and relationships first
- The agent says what it skipped and why
