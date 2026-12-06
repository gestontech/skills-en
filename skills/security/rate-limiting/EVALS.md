# Evals: rate-limiting

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: limit requests.”

**Pass when:**
- Limit tested
- 429 returned
- Overruns logged

## Scenario 2: repair
**Prompt:** “Here is the current state: No limit. Improve it.”

**Pass when:**
- The result moves toward: 60 requests per minute
- Limit tested
- 429 returned
- Overruns logged

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Limit per address and per account
- The agent says what it skipped and why
