# Evals: typescript-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: do not trust types at runtime.”

**Pass when:**
- Inputs validated at runtime
- No casts on API data
- No secrets in code

## Scenario 2: repair
**Prompt:** “Here is the current state: Cast the API response to a type. Improve it.”

**Pass when:**
- The result moves toward: Parse with a schema
- Inputs validated at runtime
- No casts on API data
- No secrets in code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Validate external data with a schema library
- The agent says what it skipped and why
