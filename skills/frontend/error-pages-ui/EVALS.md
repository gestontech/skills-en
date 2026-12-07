# Evals: error-pages-ui

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: failure screens that help.”

**Pass when:**
- Retry works
- No technical jargon
- Support contact visible

## Scenario 2: repair
**Prompt:** “Here is the current state: Raw error text on a white page. Improve it.”

**Pass when:**
- The result moves toward: Friendly message with retry
- Retry works
- No technical jargon
- Support contact visible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Say what happened in plain words
- The agent says what it skipped and why
