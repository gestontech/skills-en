# Evals: security-headers

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set protective HTTP headers.”

**Pass when:**
- Set Content-Security-Policy
- Set Strict-Transport-Security
- Set X-Content-Type-Options and frame protections

## Scenario 2: repair
**Prompt:** “Here is the current state: No security headers at all. Improve it.”

**Pass when:**
- The result moves toward: CSP, HSTS and nosniff on every response
- Set Content-Security-Policy
- Set Strict-Transport-Security
- Set X-Content-Type-Options and frame protections

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Set Content-Security-Policy
- The agent says what it skipped and why
