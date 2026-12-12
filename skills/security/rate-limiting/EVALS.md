# Evals: rate-limiting

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: limit requests.”

**Pass when:**
- Limit by user, IP and endpoint
- Use stricter limits on login and reset
- Return 429 with Retry-After

## Scenario 2: repair
**Prompt:** “Here is the current state: No limit on the login endpoint. Improve it.”

**Pass when:**
- The result moves toward: Five login attempts per minute per account
- Limit by user, IP and endpoint
- Use stricter limits on login and reset
- Return 429 with Retry-After

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Limit by user, IP and endpoint
- The agent says what it skipped and why
