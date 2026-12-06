# Evals: ai-code-review

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: review generated code.”

**Pass when:**
- No secret in code
- Tests green
- Dependencies justified

## Scenario 2: repair
**Prompt:** “Here is the current state: Accept without reading. Improve it.”

**Pass when:**
- The result moves toward: Read, test, then approve
- No secret in code
- Tests green
- Dependencies justified

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Read every modified file
- The agent says what it skipped and why
