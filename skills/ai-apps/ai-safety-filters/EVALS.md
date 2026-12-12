# Evals: ai-safety-filters

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: add sensible guardrails.”

**Pass when:**
- Filter both the input and the output
- Define what is not allowed
- Log blocked cases

## Scenario 2: repair
**Prompt:** “Here is the current state: Send anything the user types to the model. Improve it.”

**Pass when:**
- The result moves toward: A moderation check before and after the model
- Filter both the input and the output
- Define what is not allowed
- Log blocked cases

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Filter both the input and the output
- The agent says what it skipped and why
