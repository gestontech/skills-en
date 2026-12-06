# Evals: bot-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test before publishing.”

**Pass when:**
- Scenarios pass
- No empty reply
- Time measured

## Scenario 2: repair
**Prompt:** “Here is the current state: Test with one message. Improve it.”

**Pass when:**
- The result moves toward: Ten scenarios including edge cases
- Scenarios pass
- No empty reply
- Time measured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ten written scenarios
- The agent says what it skipped and why
