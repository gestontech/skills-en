# Evals: event-tracking-plan

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: track events deliberately.”

**Pass when:**
- Write each event name, trigger and properties
- Use a consistent naming scheme
- Version the plan

## Scenario 2: repair
**Prompt:** “Here is the current state: Event names invented by each developer. Improve it.”

**Pass when:**
- The result moves toward: A tracking plan document with owners
- Write each event name, trigger and properties
- Use a consistent naming scheme
- Version the plan

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write each event name, trigger and properties
- The agent says what it skipped and why
