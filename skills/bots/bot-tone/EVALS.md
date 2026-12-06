# Evals: bot-tone

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a consistent personality.”

**Pass when:**
- Same tone everywhere
- No jargon
- Replies are useful

## Scenario 2: repair
**Prompt:** “Here is the current state: “Sorry, sorry, sorry”. Improve it.”

**Pass when:**
- The result moves toward: “I did not understand. Type help”
- Same tone everywhere
- No jargon
- Replies are useful

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pick informal or formal, never both
- The agent says what it skipped and why
