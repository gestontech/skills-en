# Evals: input-sanitization-layers

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: defend in depth against bad input.”

**Pass when:**
- Each layer tested
- Limits set
- No single point of defense

## Scenario 2: repair
**Prompt:** “Here is the current state: Rely on the frontend to filter. Improve it.”

**Pass when:**
- The result moves toward: Validate on the server too
- Each layer tested
- Limits set
- No single point of defense

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Validate at the edge
- The agent says what it skipped and why
