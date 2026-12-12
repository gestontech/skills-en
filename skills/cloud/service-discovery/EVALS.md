# Evals: service-discovery

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: let services find each other.”

**Pass when:**
- Register services automatically
- Use health checks
- Avoid hard-coded addresses

## Scenario 2: repair
**Prompt:** “Here is the current state: IP addresses written into configuration files. Improve it.”

**Pass when:**
- The result moves toward: Services resolve each other by name through a registry
- Register services automatically
- Use health checks
- Avoid hard-coded addresses

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Register services automatically
- The agent says what it skipped and why
