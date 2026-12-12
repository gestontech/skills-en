# Evals: data-lineage

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: know where data comes from.”

**Pass when:**
- Record each dataset source and transformation
- Track it automatically where possible
- Show it to the people who use the data

## Scenario 2: repair
**Prompt:** “Here is the current state: Nobody knows where the revenue number comes from. Improve it.”

**Pass when:**
- The result moves toward: A lineage graph from source table to dashboard
- Record each dataset source and transformation
- Track it automatically where possible
- Show it to the people who use the data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Record each dataset source and transformation
- The agent says what it skipped and why
