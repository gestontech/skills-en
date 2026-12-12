# Evals: deduplication

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: remove duplicates safely.”

**Pass when:**
- Define what makes two records the same
- Choose a stable key
- Keep the most recent or complete record

## Scenario 2: repair
**Prompt:** “Here is the current state: Delete rows that look alike. Improve it.”

**Pass when:**
- The result moves toward: Dedupe on customer id and keep the latest update
- Define what makes two records the same
- Choose a stable key
- Keep the most recent or complete record

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define what makes two records the same
- The agent says what it skipped and why
