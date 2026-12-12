# Evals: mfa-rollout

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: introduce multi-factor authentication.”

**Pass when:**
- Start with admins and sensitive roles
- Offer authenticator apps or security keys
- Provide recovery codes

## Scenario 2: repair
**Prompt:** “Here is the current state: Force SMS codes on everyone overnight. Improve it.”

**Pass when:**
- The result moves toward: Phased rollout with app codes and recovery
- Start with admins and sensitive roles
- Offer authenticator apps or security keys
- Provide recovery codes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Start with admins and sensitive roles
- The agent says what it skipped and why
