# Evals: metrics-definitions

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: define metrics once.”

**Pass when:**
- Define each metric once in code
- Write the formula and the owner
- Version changes

## Scenario 2: repair
**Prompt:** “Here is the current state: Three dashboards with three revenue numbers. Improve it.”

**Pass when:**
- The result moves toward: A single revenue definition in the metrics layer
- Define each metric once in code
- Write the formula and the owner
- Version changes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define each metric once in code
- The agent says what it skipped and why
