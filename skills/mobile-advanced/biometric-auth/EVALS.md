# Evals: biometric-auth

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use biometrics properly.”

**Pass when:**
- System API used
- Fallback present
- Changes handled

## Scenario 2: repair
**Prompt:** “Here is the current state: Custom fingerprint screen. Improve it.”

**Pass when:**
- The result moves toward: System biometric prompt
- System API used
- Fallback present
- Changes handled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use system prompts only
- The agent says what it skipped and why
