# Evals: api-auth-choices

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: pick an authentication method.”

**Pass when:**
- Scopes defined
- Keys revocable
- Expiry set

## Scenario 2: repair
**Prompt:** “Here is the current state: One master key for all clients. Improve it.”

**Pass when:**
- The result moves toward: Scoped keys
- Scopes defined
- Keys revocable
- Expiry set

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use API keys for simple server use
- The agent says what it skipped and why
