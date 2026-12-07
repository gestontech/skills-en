# Evals: data-quality-checks

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: catch bad data early.”

**Pass when:**
- Checks run every load
- Critical failures stop the pipeline
- Results stored

## Scenario 2: repair
**Prompt:** “Here is the current state: Discover bad data in a dashboard. Improve it.”

**Pass when:**
- The result moves toward: Fail the load with a clear message
- Checks run every load
- Critical failures stop the pipeline
- Results stored

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check nulls, ranges and uniqueness
- The agent says what it skipped and why
