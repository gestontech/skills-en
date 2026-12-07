# Evals: data-lineage

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: know where data comes from.”

**Pass when:**
- Lineage documented
- Owners named
- Impact of a change visible

## Scenario 2: repair
**Prompt:** “Here is the current state: Nobody knows what feeds the report. Improve it.”

**Pass when:**
- The result moves toward: A lineage map
- Lineage documented
- Owners named
- Impact of a change visible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Record source and transformations
- The agent says what it skipped and why
