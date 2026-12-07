# Evals: security-headers

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set protective http headers.”

**Pass when:**
- Headers verified by a scanner
- HSTS on
- CSP tested

## Scenario 2: repair
**Prompt:** “Here is the current state: No security headers. Improve it.”

**Pass when:**
- The result moves toward: A strict header set
- Headers verified by a scanner
- HSTS on
- CSP tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Send Content-Security-Policy
- The agent says what it skipped and why
