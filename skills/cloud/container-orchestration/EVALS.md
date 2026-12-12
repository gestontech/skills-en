# Evals: container-orchestration

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run containers reliably.”

**Pass when:**
- Define resource requests and limits
- Use readiness and liveness probes
- Roll out with a strategy that keeps capacity

## Scenario 2: repair
**Prompt:** “Here is the current state: Containers with no limits that starve each other. Improve it.”

**Pass when:**
- The result moves toward: Requests and limits plus probes on every service
- Define resource requests and limits
- Use readiness and liveness probes
- Roll out with a strategy that keeps capacity

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define resource requests and limits
- The agent says what it skipped and why
