# Evals: biometric-auth

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use biometrics properly.”

**Pass when:**
- Use the platform biometric APIs
- Offer a fallback such as a PIN
- Never store biometric data yourself

## Scenario 2: repair
**Prompt:** “Here is the current state: Roll your own fingerprint check. Improve it.”

**Pass when:**
- The result moves toward: System biometric prompt unlocking a keystore key
- Use the platform biometric APIs
- Offer a fallback such as a PIN
- Never store biometric data yourself

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the platform biometric APIs
- The agent says what it skipped and why
