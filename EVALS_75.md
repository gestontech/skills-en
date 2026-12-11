# Evals: runway-planning

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: plan cash.”

**Pass when:**
- Burn tracked
- Runway known
- Triggers written

## Scenario 2: repair
**Prompt:** “Here is the current state: Hope the next deal closes. Improve it.”

**Pass when:**
- The result moves toward: Plan scenarios
- Burn tracked
- Runway known
- Triggers written

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Track monthly burn
- The agent says what it skipped and why
