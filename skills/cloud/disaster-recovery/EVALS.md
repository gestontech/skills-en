# Evals: disaster-recovery

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: recover from the worst day.”

**Pass when:**
- Set recovery time and data loss goals
- Back up to another region
- Write the recovery steps down

## Scenario 2: repair
**Prompt:** “Here is the current state: A plan that has never been tried. Improve it.”

**Pass when:**
- The result moves toward: A restore drill with measured recovery time
- Set recovery time and data loss goals
- Back up to another region
- Write the recovery steps down

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Set recovery time and data loss goals
- The agent says what it skipped and why
