# Evals: saying-no

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: decline without damage.”

**Pass when:**
- Reply is polite
- Reason is brief
- Alternative offered

## Scenario 2: repair
**Prompt:** “Here is the current state: Say yes then miss the deadline. Improve it.”

**Pass when:**
- The result moves toward: “I cannot this week, I can do it Friday”
- Reply is polite
- Reason is brief
- Alternative offered

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Thank them first
- The agent says what it skipped and why
