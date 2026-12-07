# Evals: password-reset-flow

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: reset passwords safely.”

**Pass when:**
- Link single-use
- Expiry short
- No account enumeration

## Scenario 2: repair
**Prompt:** “Here is the current state: “No account with that email”. Improve it.”

**Pass when:**
- The result moves toward: “If an account exists, we sent a link”
- Link single-use
- Expiry short
- No account enumeration

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Send a single-use link
- The agent says what it skipped and why
