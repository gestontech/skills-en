# Evals: client-routing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: routing that feels solid.”

**Pass when:**
- Give every view its own URL
- Keep back and forward working
- Handle unknown routes

## Scenario 2: repair
**Prompt:** “Here is the current state: A single URL for the whole app. Improve it.”

**Pass when:**
- The result moves toward: /orders/42 opens that order directly
- Give every view its own URL
- Keep back and forward working
- Handle unknown routes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Give every view its own URL
- The agent says what it skipped and why
