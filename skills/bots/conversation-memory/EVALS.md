# Evals: conversation-memory

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep context.”

**Pass when:**
- Store only the context you need
- Keep it per user with an expiry
- Summarize old turns to save space

## Scenario 2: repair
**Prompt:** “Here is the current state: Keep every message forever for all users. Improve it.”

**Pass when:**
- The result moves toward: Last six turns plus a summary, deleted after 30 days
- Store only the context you need
- Keep it per user with an expiry
- Summarize old turns to save space

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Store only the context you need
- The agent says what it skipped and why
