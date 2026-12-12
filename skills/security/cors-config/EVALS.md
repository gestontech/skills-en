# Evals: cors-config

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: configure CORS.”

**Pass when:**
- Allow only the origins you trust
- Never combine a wildcard origin with credentials
- Limit methods and headers

## Scenario 2: repair
**Prompt:** “Here is the current state: Access-Control-Allow-Origin star with cookies. Improve it.”

**Pass when:**
- The result moves toward: An allowlist with the exact front-end origin
- Allow only the origins you trust
- Never combine a wildcard origin with credentials
- Limit methods and headers

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Allow only the origins you trust
- The agent says what it skipped and why
