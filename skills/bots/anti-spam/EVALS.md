# Evals: anti-spam

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect against abuse.”

**Pass when:**
- Rate limit each user and each chat
- Block repeated and identical messages
- Verify new users when abuse starts

## Scenario 2: repair
**Prompt:** “Here is the current state: No limits, so one user floods the bot. Improve it.”

**Pass when:**
- The result moves toward: Ten messages per minute per user with a cooldown
- Rate limit each user and each chat
- Block repeated and identical messages
- Verify new users when abuse starts

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Rate limit each user and each chat
- The agent says what it skipped and why
