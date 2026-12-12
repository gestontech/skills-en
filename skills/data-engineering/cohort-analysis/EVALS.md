# Evals: cohort-analysis

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: understand behavior over time.”

**Pass when:**
- Define cohorts by a start event and date
- Measure the same behavior over time
- Compare cohorts side by side

## Scenario 2: repair
**Prompt:** “Here is the current state: Average everyone together. Improve it.”

**Pass when:**
- The result moves toward: Retention by signup month in a table
- Define cohorts by a start event and date
- Measure the same behavior over time
- Compare cohorts side by side

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define cohorts by a start event and date
- The agent says what it skipped and why
