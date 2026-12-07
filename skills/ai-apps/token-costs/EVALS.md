# Evals: token-costs

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: control model spending.”

**Pass when:**
- Cost per request tracked
- Limits enforced
- Cache hit rate known

## Scenario 2: repair
**Prompt:** “Here is the current state: Send full history every time. Improve it.”

**Pass when:**
- The result moves toward: Summarize older turns
- Cost per request tracked
- Limits enforced
- Cache hit rate known

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Measure tokens per request
- The agent says what it skipped and why
