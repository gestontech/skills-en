# Evals: observability

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: see what the system is doing.”

**Pass when:**
- Collect logs, metrics and traces
- Add a request id everywhere
- Build a dashboard for the key signals

## Scenario 2: repair
**Prompt:** “Here is the current state: Look at server logs only after complaints. Improve it.”

**Pass when:**
- The result moves toward: Dashboard with latency, errors and traffic
- Collect logs, metrics and traces
- Add a request id everywhere
- Build a dashboard for the key signals

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Collect logs, metrics and traces
- The agent says what it skipped and why
