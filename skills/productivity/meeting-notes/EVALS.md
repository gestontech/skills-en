# Evals: meeting-notes

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: take notes that get used.”

**Pass when:**
- Write the decisions and the actions
- Give each action an owner and a date
- Share notes within a day

## Scenario 2: repair
**Prompt:** “Here is the current state: A meeting with no notes and no follow-up. Improve it.”

**Pass when:**
- The result moves toward: Notes with three decisions and five owned actions
- Write the decisions and the actions
- Give each action an owner and a date
- Share notes within a day

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write the decisions and the actions
- The agent says what it skipped and why
