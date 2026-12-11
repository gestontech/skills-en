# Evals: ml-pipelines

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: automate training and deployment.”

**Pass when:**
- Pipeline reproducible
- Gates automated
- Rollback tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Manual copying of model files. Improve it.”

**Pass when:**
- The result moves toward: Automated pipeline
- Pipeline reproducible
- Gates automated
- Rollback tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Script every step from data to model
- The agent says what it skipped and why
