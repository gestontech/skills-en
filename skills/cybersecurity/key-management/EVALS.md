# Evals: key-management

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage cryptographic keys.”

**Pass when:**
- Generate keys with a secure source
- Store them in a key service or hardware module
- Limit who can use them

## Scenario 2: repair
**Prompt:** “Here is the current state: An encryption key stored next to the data. Improve it.”

**Pass when:**
- The result moves toward: Keys in a key service with an access policy
- Generate keys with a secure source
- Store them in a key service or hardware module
- Limit who can use them

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Generate keys with a secure source
- The agent says what it skipped and why
