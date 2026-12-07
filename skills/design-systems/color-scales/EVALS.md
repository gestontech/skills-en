# Evals: color-scales

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build usable color scales.”

**Pass when:**
- Scales generated
- Pairs checked
- States defined

## Scenario 2: repair
**Prompt:** “Here is the current state: Pick colors by eye each time. Improve it.”

**Pass when:**
- The result moves toward: Numbered scales with contrast pairs
- Scales generated
- Pairs checked
- States defined

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Generate steps from a base color
- The agent says what it skipped and why
