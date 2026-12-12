# Evals: multi-region-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: plan beyond one region.”

**Pass when:**
- Decide whether you need it
- Replicate data deliberately
- Plan failover and fail back

## Scenario 2: repair
**Prompt:** “Here is the current state: Deploy to two regions without a data plan. Improve it.”

**Pass when:**
- The result moves toward: Active-passive with tested failover
- Decide whether you need it
- Replicate data deliberately
- Plan failover and fail back

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Decide whether you need it
- The agent says what it skipped and why
