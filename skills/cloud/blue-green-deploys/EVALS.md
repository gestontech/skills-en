# Evals: blue-green-deploys

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: switch versions without downtime.”

**Pass when:**
- Keep two identical environments
- Deploy to the idle one and test it
- Switch traffic at the load balancer

## Scenario 2: repair
**Prompt:** “Here is the current state: Stop the app, deploy, start it again. Improve it.”

**Pass when:**
- The result moves toward: Green tested, traffic switched, blue kept for rollback
- Keep two identical environments
- Deploy to the idle one and test it
- Switch traffic at the load balancer

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep two identical environments
- The agent says what it skipped and why
