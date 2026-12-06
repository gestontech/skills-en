# Evals: retention

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make people come back.”

**Pass when:**
- Return rate measured
- Reminders limited
- Churn reasons noted

## Scenario 2: repair
**Prompt:** “Here is the current state: Generic daily reminder. Improve it.”

**Pass when:**
- The result moves toward: Reminder after an unfinished action
- Return rate measured
- Reminders limited
- Churn reasons noted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Identify the target habit
- The agent says what it skipped and why
