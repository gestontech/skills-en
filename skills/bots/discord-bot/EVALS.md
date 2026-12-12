# Evals: discord-bot

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a well-behaved Discord bot.”

**Pass when:**
- Request only the intents and permissions you need
- Use slash commands
- Handle rate limits from the API

## Scenario 2: repair
**Prompt:** “Here is the current state: Administrator permission and the token in the code. Improve it.”

**Pass when:**
- The result moves toward: Slash commands, minimal permissions and a secret token
- Request only the intents and permissions you need
- Use slash commands
- Handle rate limits from the API

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Request only the intents and permissions you need
- The agent says what it skipped and why
