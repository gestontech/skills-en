# Evals: content-calendar

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: plan creative output.”

**Pass when:**
- Calendar visible
- Batches scheduled
- Results reviewed

## Scenario 2: repair
**Prompt:** “Here is the current state: Create the night before. Improve it.”

**Pass when:**
- The result moves toward: Plan ahead
- Calendar visible
- Batches scheduled
- Results reviewed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Plan four weeks ahead
- The agent says what it skipped and why
