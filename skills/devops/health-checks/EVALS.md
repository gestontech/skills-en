# Evals: health-checks

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: know if the service is alive.”

**Pass when:**
- Endpoint responds in under 1 second
- Dependencies checked
- Alert tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Always returns OK. Improve it.”

**Pass when:**
- The result moves toward: Returns OK only if the database answers
- Endpoint responds in under 1 second
- Dependencies checked
- Alert tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Expose a health endpoint
- The agent says what it skipped and why
