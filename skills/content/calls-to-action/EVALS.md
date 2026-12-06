# Evals: calls-to-action

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: calls to action.”

**Pass when:**
- Button visible
- Text precise
- Single goal

## Scenario 2: repair
**Prompt:** “Here is the current state: “Click here”. Improve it.”

**Pass when:**
- The result moves toward: “Get my free quote”
- Button visible
- Text precise
- Single goal

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Action verb
- The agent says what it skipped and why
