# Evals: dataset-versioning

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: version your data.”

**Pass when:**
- Versions recorded
- Splits fixed
- Licenses noted

## Scenario 2: repair
**Prompt:** “Here is the current state: Overwrite the training file. Improve it.”

**Pass when:**
- The result moves toward: Immutable versions
- Versions recorded
- Splits fixed
- Licenses noted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Record dataset versions with each model
- The agent says what it skipped and why
