# Evals: firmware-updates

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: update devices safely.”

**Pass when:**
- Rollback tested
- Signature checked
- Staged rollout

## Scenario 2: repair
**Prompt:** “Here is the current state: Update all devices at once. Improve it.”

**Pass when:**
- The result moves toward: Staged rollout
- Rollback tested
- Signature checked
- Staged rollout

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Support over-the-air updates
- The agent says what it skipped and why
