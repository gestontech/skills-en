# Evals: time-series-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle time-based data.”

**Pass when:**
- Store timestamps in UTC
- Handle missing and late data
- Resample deliberately

## Scenario 2: repair
**Prompt:** “Here is the current state: Shuffle time-based data before splitting. Improve it.”

**Pass when:**
- The result moves toward: Train on the past and test on the future
- Store timestamps in UTC
- Handle missing and late data
- Resample deliberately

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Store timestamps in UTC
- The agent says what it skipped and why
