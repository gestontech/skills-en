# Evals: serverless-functions

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use functions well.”

**Pass when:**
- Timeout set
- No local state
- Cold start measured

## Scenario 2: repair
**Prompt:** “Here is the current state: Long job in a short function. Improve it.”

**Pass when:**
- The result moves toward: Queue the long job
- Timeout set
- No local state
- Cold start measured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep functions small
- The agent says what it skipped and why
