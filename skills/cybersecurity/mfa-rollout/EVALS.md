# Evals: mfa-rollout

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: introduce multi-factor authentication.”

**Pass when:**
- Recovery codes shown
- Enrollment simple
- Support prepared

## Scenario 2: repair
**Prompt:** “Here is the current state: Force SMS codes on everyone. Improve it.”

**Pass when:**
- The result moves toward: Offer passkeys and apps
- Recovery codes shown
- Enrollment simple
- Support prepared

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Offer authenticator apps or passkeys first
- The agent says what it skipped and why
