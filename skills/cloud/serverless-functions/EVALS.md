# Evals: serverless-functions

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use functions well.”

**Pass when:**
- Keep functions small and single-purpose
- Design for cold starts
- Set timeouts and memory deliberately

## Scenario 2: repair
**Prompt:** “Here is the current state: One huge function that does everything. Improve it.”

**Pass when:**
- The result moves toward: A short function triggered by a queue message
- Keep functions small and single-purpose
- Design for cold starts
- Set timeouts and memory deliberately

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep functions small and single-purpose
- The agent says what it skipped and why
