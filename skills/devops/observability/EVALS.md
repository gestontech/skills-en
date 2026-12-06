# Evals: observability

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: see what the system is doing.”

**Pass when:**
- Dashboard for main flow
- Alerts actionable
- Trace ids in logs

## Scenario 2: repair
**Prompt:** “Here is the current state: Grep through server files. Improve it.”

**Pass when:**
- The result moves toward: Search by request id
- Dashboard for main flow
- Alerts actionable
- Trace ids in logs

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Logs, metrics and traces
- The agent says what it skipped and why
