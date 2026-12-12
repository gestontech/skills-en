# Evals: daily-planning

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: plan the day in five minutes.”

**Pass when:**
- List three outcomes for the day
- Put the hardest one first
- Block time for it

## Scenario 2: repair
**Prompt:** “Here is the current state: A list of twenty tasks with no order. Improve it.”

**Pass when:**
- The result moves toward: Three goals and a calendar block for the first
- List three outcomes for the day
- Put the hardest one first
- Block time for it

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List three outcomes for the day
- The agent says what it skipped and why
