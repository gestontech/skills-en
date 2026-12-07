# Evals: log-aggregation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: collect logs in one place.”

**Pass when:**
- One search covers all services
- Fields consistent
- Retention set

## Scenario 2: repair
**Prompt:** “Here is the current state: SSH into each server. Improve it.”

**Pass when:**
- The result moves toward: Central search
- One search covers all services
- Fields consistent
- Retention set

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ship logs from every service
- The agent says what it skipped and why
