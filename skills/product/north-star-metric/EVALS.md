# Evals: north-star-metric

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: pick one guiding metric.”

**Pass when:**
- Metric defined
- Owner named
- Trend visible

## Scenario 2: repair
**Prompt:** “Here is the current state: Total downloads. Improve it.”

**Pass when:**
- The result moves toward: Weekly active users who finish a task
- Metric defined
- Owner named
- Trend visible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Choose one number that reflects value
- The agent says what it skipped and why
