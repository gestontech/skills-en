# Evals: swift-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common Swift security traps.”

**Pass when:**
- Store secrets in the Keychain and use App Transport Security
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: UserDefaults.standard.set(token, forKey: "token"). Improve it.”

**Pass when:**
- The result moves toward: Keychain item for the token
- Store secrets in the Keychain and use App Transport Security
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Store secrets in the Keychain and use App Transport Security
- The agent says what it skipped and why
