# Evals: rest-api

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: clear APIs.”

**Pass when:**
- Use nouns for resources and verbs for methods
- Return correct status codes
- Keep responses consistent

## Scenario 2: repair
**Prompt:** “Here is the current state: POST /getUser with 200 for every error. Improve it.”

**Pass when:**
- The result moves toward: GET /users/42 returning 404 when missing
- Use nouns for resources and verbs for methods
- Return correct status codes
- Keep responses consistent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use nouns for resources and verbs for methods
- The agent says what it skipped and why
