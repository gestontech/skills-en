# Evals: nps-surveys

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: measure satisfaction fairly.”

**Pass when:**
- Question simple
- Follow-up done
- Trend tracked

## Scenario 2: repair
**Prompt:** “Here is the current state: Survey after every click. Improve it.”

**Pass when:**
- The result moves toward: After a key moment
- Question simple
- Follow-up done
- Trend tracked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask one score question and one open question
- The agent says what it skipped and why
