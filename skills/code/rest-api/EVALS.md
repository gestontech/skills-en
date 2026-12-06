# Evals: rest-api

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: clear apis.”

**Pass when:**
- Correct HTTP codes
- Uniform error responses
- Pagination in place

## Scenario 2: repair
**Prompt:** “Here is the current state: GET /getUsers. Improve it.”

**Pass when:**
- The result moves toward: GET /v1/users
- Correct HTTP codes
- Uniform error responses
- Pagination in place

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Plural resource names
- The agent says what it skipped and why
