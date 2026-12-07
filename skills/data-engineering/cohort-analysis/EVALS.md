# Evals: cohort-analysis

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: understand behavior over time.”

**Pass when:**
- Cohorts defined
- Retention charted
- Changes explained

## Scenario 2: repair
**Prompt:** “Here is the current state: Look at the overall average only. Improve it.”

**Pass when:**
- The result moves toward: Retention by signup month
- Cohorts defined
- Retention charted
- Changes explained

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Group users by start period
- The agent says what it skipped and why
