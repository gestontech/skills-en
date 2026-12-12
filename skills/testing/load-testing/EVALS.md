# Evals: load-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: know your limits before users do.”

**Pass when:**
- Define target traffic and limits
- Test a production-like environment
- Ramp up gradually

## Scenario 2: repair
**Prompt:** “Here is the current state: Test only after launch day problems. Improve it.”

**Pass when:**
- The result moves toward: Ramp to 500 users and note where latency rises
- Define target traffic and limits
- Test a production-like environment
- Ramp up gradually

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define target traffic and limits
- The agent says what it skipped and why
