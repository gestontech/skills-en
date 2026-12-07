# Evals: task-breaking

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: break big tasks into small ones.”

**Pass when:**
- Next action clear
- Steps testable
- Risk addressed

## Scenario 2: repair
**Prompt:** “Here is the current state: Task called “build the app”. Improve it.”

**Pass when:**
- The result moves toward: “Create the sign-in screen”
- Next action clear
- Steps testable
- Risk addressed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define the finished state
- The agent says what it skipped and why
