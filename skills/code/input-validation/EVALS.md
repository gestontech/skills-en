# Evals: input-validation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: never trust input.”

**Pass when:**
- Rejections tested
- Size limits set
- Server validation

## Scenario 2: repair
**Prompt:** “Here is the current state: Validation only in the browser. Improve it.”

**Pass when:**
- The result moves toward: Validation on the server
- Rejections tested
- Size limits set
- Server validation

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Validate type, size and format
- The agent says what it skipped and why
