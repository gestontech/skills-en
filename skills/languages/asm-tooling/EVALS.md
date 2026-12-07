# Evals: asm-tooling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep assembly readable.”

**Pass when:**
- Labels consistent
- Output verified
- Versions noted

## Scenario 2: repair
**Prompt:** “Here is the current state: Anonymous labels everywhere. Improve it.”

**Pass when:**
- The result moves toward: Named labels
- Labels consistent
- Output verified
- Versions noted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use consistent label names
- The agent says what it skipped and why
