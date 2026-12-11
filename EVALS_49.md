# Evals: rate-limit-headers

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: communicate limits.”

**Pass when:**
- Headers present
- 429 tested
- Docs updated

## Scenario 2: repair
**Prompt:** “Here is the current state: Silent throttling. Improve it.”

**Pass when:**
- The result moves toward: Clear headers
- Headers present
- 429 tested
- Docs updated

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Return limit, remaining and reset headers
- The agent says what it skipped and why
