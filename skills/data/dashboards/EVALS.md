# Evals: dashboards

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: dashboards that get used.”

**Pass when:**
- Start from the decision the dashboard supports
- Show few, clear metrics
- Label units and time ranges

## Scenario 2: repair
**Prompt:** “Here is the current state: Forty charts with no question behind them. Improve it.”

**Pass when:**
- The result moves toward: Five metrics with an owner and last-updated time
- Start from the decision the dashboard supports
- Show few, clear metrics
- Label units and time ranges

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Start from the decision the dashboard supports
- The agent says what it skipped and why
