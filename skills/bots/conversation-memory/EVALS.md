# Evals: conversation-memory

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep context.”

**Pass when:**
- Context respected
- Erase tested
- No sensitive data

## Scenario 2: repair
**Prompt:** “Here is the current state: Forgets the previous question. Improve it.”

**Pass when:**
- The result moves toward: Understands “and for tomorrow?”
- Context respected
- Erase tested
- No sensitive data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Remember the last 10 exchanges
- The agent says what it skipped and why
