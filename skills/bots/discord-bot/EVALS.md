# Evals: discord-bot

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a well-behaved discord bot.”

**Pass when:**
- Only needed intents
- Slash commands registered
- Permissions documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Admin permission for everything. Improve it.”

**Pass when:**
- The result moves toward: Only the required permissions
- Only needed intents
- Slash commands registered
- Permissions documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Request minimal intents
- The agent says what it skipped and why
