# Evals: jwt-pitfalls

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use tokens correctly.”

**Pass when:**
- Expiry under 15 minutes
- Algorithm pinned
- No sensitive data in payload

## Scenario 2: repair
**Prompt:** “Here is the current state: Token valid for a year. Improve it.”

**Pass when:**
- The result moves toward: Access token of 10 minutes plus refresh
- Expiry under 15 minutes
- Algorithm pinned
- No sensitive data in payload

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Short expiry
- The agent says what it skipped and why
