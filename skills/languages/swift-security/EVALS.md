# Evals: swift-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid ios security traps.”

**Pass when:**
- Keychain used
- ATS on
- No secrets in bundle

## Scenario 2: repair
**Prompt:** “Here is the current state: API key in the source. Improve it.”

**Pass when:**
- The result moves toward: Server-issued short-lived token
- Keychain used
- ATS on
- No secrets in bundle

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Store secrets in the Keychain
- The agent says what it skipped and why
