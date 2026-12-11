# Evals: connection-pooling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: pool connections properly.”

**Pass when:**
- Pool sized
- Timeouts set
- Waiting measured

## Scenario 2: repair
**Prompt:** “Here is the current state: One connection per request. Improve it.”

**Pass when:**
- The result moves toward: A shared pool
- Pool sized
- Timeouts set
- Waiting measured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a pooler
- The agent says what it skipped and why
