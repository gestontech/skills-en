# Evals: frontend-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect the browser side.”

**Pass when:**
- Escape or sanitize untrusted content
- Use a Content Security Policy
- Keep tokens out of local storage when you can

## Scenario 2: repair
**Prompt:** “Here is the current state: Render user HTML directly into the page. Improve it.”

**Pass when:**
- The result moves toward: Render text safely and set a strict CSP
- Escape or sanitize untrusted content
- Use a Content Security Policy
- Keep tokens out of local storage when you can

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Escape or sanitize untrusted content
- The agent says what it skipped and why
