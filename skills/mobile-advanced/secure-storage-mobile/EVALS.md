# Evals: secure-storage-mobile

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: store sensitive data safely.”

**Pass when:**
- Use the system keychain or keystore
- Never store secrets in preferences or plain files
- Encrypt local databases with sensitive data

## Scenario 2: repair
**Prompt:** “Here is the current state: Tokens saved in plain preferences. Improve it.”

**Pass when:**
- The result moves toward: Token stored in the platform keystore
- Use the system keychain or keystore
- Never store secrets in preferences or plain files
- Encrypt local databases with sensitive data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the system keychain or keystore
- The agent says what it skipped and why
