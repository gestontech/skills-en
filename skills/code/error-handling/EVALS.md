# Evals: error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle errors without hiding them.”

**Pass when:**
- Every error logged
- Useful user message
- Resources closed

## Scenario 2: repair
**Prompt:** “Here is the current state: Empty catch block. Improve it.”

**Pass when:**
- The result moves toward: Log and inform
- Every error logged
- Useful user message
- Resources closed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never swallow an error silently
- The agent says what it skipped and why
