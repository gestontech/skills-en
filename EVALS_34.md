# Evals: replication-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: replicate for resilience and reads.”

**Pass when:**
- Lag monitored
- Failover rehearsed
- Reads tolerant of lag

## Scenario 2: repair
**Prompt:** “Here is the current state: Read your own writes from a lagging replica. Improve it.”

**Pass when:**
- The result moves toward: Route to the primary
- Lag monitored
- Failover rehearsed
- Reads tolerant of lag

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use asynchronous replicas for reads
- The agent says what it skipped and why
