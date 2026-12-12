# Evals: feature-engineering-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prepare inputs for models.”

**Pass when:**
- Use only data available at prediction time
- Keep training and serving code the same
- Document each feature

## Scenario 2: repair
**Prompt:** “Here is the current state: A feature that includes the answer. Improve it.”

**Pass when:**
- The result moves toward: Features computed by one shared function
- Use only data available at prediction time
- Keep training and serving code the same
- Document each feature

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use only data available at prediction time
- The agent says what it skipped and why
