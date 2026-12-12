# Evals: log-aggregation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: collect logs in one place.”

**Pass when:**
- Send all logs to one searchable place
- Use structured formats
- Keep retention and cost in check

## Scenario 2: repair
**Prompt:** “Here is the current state: SSH into each server to read log files. Improve it.”

**Pass when:**
- The result moves toward: Central search over JSON logs from every service
- Send all logs to one searchable place
- Use structured formats
- Keep retention and cost in check

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Send all logs to one searchable place
- The agent says what it skipped and why
