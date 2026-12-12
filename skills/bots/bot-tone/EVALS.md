# Evals: bot-tone

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a consistent personality.”

**Pass when:**
- Choose a voice and keep it everywhere
- Be brief and clear
- Say clearly that it is a bot

## Scenario 2: repair
**Prompt:** “Here is the current state: Formal in one reply, slang in the next. Improve it.”

**Pass when:**
- The result moves toward: A friendly, short voice that identifies as a bot
- Choose a voice and keep it everywhere
- Be brief and clear
- Say clearly that it is a bot

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Choose a voice and keep it everywhere
- The agent says what it skipped and why
