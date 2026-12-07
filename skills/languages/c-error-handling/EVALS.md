# Evals: c-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle c errors.”

**Pass when:**
- No ignored returns
- Cleanup consistent
- No leaks on errors

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignore the result of malloc. Improve it.”

**Pass when:**
- The result moves toward: Check and clean up
- No ignored returns
- Cleanup consistent
- No leaks on errors

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check every return value
- The agent says what it skipped and why
