# Evals: component-api-consistency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make components predictable.”

**Pass when:**
- Use the same prop names for the same ideas
- Provide sensible defaults
- Keep the surface small

## Scenario 2: repair
**Prompt:** “Here is the current state: Button uses type, Link uses kind and Tag uses variant. Improve it.”

**Pass when:**
- The result moves toward: All components use variant and size
- Use the same prop names for the same ideas
- Provide sensible defaults
- Keep the surface small

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the same prop names for the same ideas
- The agent says what it skipped and why
