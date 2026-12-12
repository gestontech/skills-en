# Evals: csrf-protection

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prevent cross-site request forgery.”

**Pass when:**
- Use anti-CSRF tokens on state-changing requests
- Set SameSite on session cookies
- Check the Origin header

## Scenario 2: repair
**Prompt:** “Here is the current state: A delete link that works from any website. Improve it.”

**Pass when:**
- The result moves toward: Token on every form plus SameSite=Lax cookies
- Use anti-CSRF tokens on state-changing requests
- Set SameSite on session cookies
- Check the Origin header

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use anti-CSRF tokens on state-changing requests
- The agent says what it skipped and why
