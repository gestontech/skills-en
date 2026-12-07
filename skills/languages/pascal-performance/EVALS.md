# Evals: pascal-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up pascal programs.”

**Pass when:**
- Profile reviewed
- Copies avoided
- Strings efficient

## Scenario 2: repair
**Prompt:** “Here is the current state: Concatenate in a huge loop. Improve it.”

**Pass when:**
- The result moves toward: String builder
- Profile reviewed
- Copies avoided
- Strings efficient

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pass large values as const
- The agent says what it skipped and why
