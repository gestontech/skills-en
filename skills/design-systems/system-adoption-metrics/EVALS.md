# Evals: system-adoption-metrics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: measure system usage.”

**Pass when:**
- Track which components products use
- Measure custom copies of existing components
- Collect satisfaction feedback

## Scenario 2: repair
**Prompt:** “Here is the current state: Guess whether anyone uses the system. Improve it.”

**Pass when:**
- The result moves toward: A dashboard of component usage per product
- Track which components products use
- Measure custom copies of existing components
- Collect satisfaction feedback

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Track which components products use
- The agent says what it skipped and why
