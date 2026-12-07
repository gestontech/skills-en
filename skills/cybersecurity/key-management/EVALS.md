# Evals: key-management

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage cryptographic keys.”

**Pass when:**
- No keys in code
- Rotation planned
- Access audited

## Scenario 2: repair
**Prompt:** “Here is the current state: Invent your own encryption. Improve it.”

**Pass when:**
- The result moves toward: Use a vetted library
- No keys in code
- Rotation planned
- Access audited

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Generate keys with trusted libraries
- The agent says what it skipped and why
