# Evals: token-costs

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: control model spending.”

**Pass when:**
- Measure tokens per request
- Trim the prompt and the context
- Cache repeated results

## Scenario 2: repair
**Prompt:** “Here is the current state: No idea what each request costs. Improve it.”

**Pass when:**
- The result moves toward: Cost per request logged and capped per user
- Measure tokens per request
- Trim the prompt and the context
- Cache repeated results

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Measure tokens per request
- The agent says what it skipped and why
