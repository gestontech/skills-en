# Evals: frontend-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect the browser side.”

**Pass when:**
- Headers set
- No secrets in the bundle
- Input sanitized

## Scenario 2: repair
**Prompt:** “Here is the current state: API key in the JavaScript bundle. Improve it.”

**Pass when:**
- The result moves toward: Key kept on the server
- Headers set
- No secrets in the bundle
- Input sanitized

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never trust client checks alone
- The agent says what it skipped and why
