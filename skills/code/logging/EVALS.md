# Evals: logging

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: useful logs.”

**Pass when:**
- Use levels such as info, warn and error
- Include a request id and context
- Never log secrets or personal data

## Scenario 2: repair
**Prompt:** “Here is the current state: console.log everywhere with passwords included. Improve it.”

**Pass when:**
- The result moves toward: Structured JSON log with level and request id
- Use levels such as info, warn and error
- Include a request id and context
- Never log secrets or personal data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use levels such as info, warn and error
- The agent says what it skipped and why
