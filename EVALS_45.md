# Evals: error-formats

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: return useful errors.”

**Pass when:**
- Shape uniform
- Codes documented
- No stack traces

## Scenario 2: repair
**Prompt:** “Here is the current state: HTTP 200 with an error inside. Improve it.”

**Pass when:**
- The result moves toward: Proper status and body
- Shape uniform
- Codes documented
- No stack traces

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use one error shape everywhere
- The agent says what it skipped and why
