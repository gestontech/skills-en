# Evals: conversation-ui

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: chat interfaces that work.”

**Pass when:**
- Retry works
- History saved
- Errors explained

## Scenario 2: repair
**Prompt:** “Here is the current state: Chat that cannot be corrected. Improve it.”

**Pass when:**
- The result moves toward: Edit and resend
- Retry works
- History saved
- Errors explained

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Show typing state
- The agent says what it skipped and why
