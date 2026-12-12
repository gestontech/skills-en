# Evals: alerting-rules

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: alerts people respond to.”

**Pass when:**
- Alert on user impact, not every metric
- Give each alert an owner and a runbook
- Set thresholds from real data

## Scenario 2: repair
**Prompt:** “Here is the current state: Fifty alerts a day that everyone mutes. Improve it.”

**Pass when:**
- The result moves toward: One alert on error rate with a runbook link
- Alert on user impact, not every metric
- Give each alert an owner and a runbook
- Set thresholds from real data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Alert on user impact, not every metric
- The agent says what it skipped and why
