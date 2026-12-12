# Evals: load-balancing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: spread traffic safely.”

**Pass when:**
- Use health checks to drop bad instances
- Spread traffic across zones
- Set sensible timeouts

## Scenario 2: repair
**Prompt:** “Here is the current state: One server behind a DNS name. Improve it.”

**Pass when:**
- The result moves toward: A balancer across three zones with health checks
- Use health checks to drop bad instances
- Spread traffic across zones
- Set sensible timeouts

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use health checks to drop bad instances
- The agent says what it skipped and why
