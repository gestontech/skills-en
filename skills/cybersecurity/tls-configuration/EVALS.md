# Evals: tls-configuration

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: configure tls correctly.”

**Pass when:**
- Grade A on a scanner
- Auto-renewal
- HTTP redirected

## Scenario 2: repair
**Prompt:** “Here is the current state: Expired certificates. Improve it.”

**Pass when:**
- The result moves toward: Automated renewals
- Grade A on a scanner
- Auto-renewal
- HTTP redirected

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use modern versions only
- The agent says what it skipped and why
