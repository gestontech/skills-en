# Evals: launch-checklist

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: launch without surprises.”

**Pass when:**
- Check analytics, errors and backups work
- Test sign-up and payment end to end
- Prepare support answers and rollback

## Scenario 2: repair
**Prompt:** “Here is the current state: Launch on Friday evening with no monitoring. Improve it.”

**Pass when:**
- The result moves toward: Checklist done, rollback ready, launch on Tuesday
- Check analytics, errors and backups work
- Test sign-up and payment end to end
- Prepare support answers and rollback

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check analytics, errors and backups work
- The agent says what it skipped and why
