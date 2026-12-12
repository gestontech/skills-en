# Evals: release-trains

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: ship on a rhythm.”

**Pass when:**
- Release on a fixed schedule
- Cut a branch and stabilize it
- Use staged rollouts

## Scenario 2: repair
**Prompt:** “Here is the current state: Release whenever something feels ready. Improve it.”

**Pass when:**
- The result moves toward: A release every two weeks with a code freeze
- Release on a fixed schedule
- Cut a branch and stabilize it
- Use staged rollouts

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Release on a fixed schedule
- The agent says what it skipped and why
