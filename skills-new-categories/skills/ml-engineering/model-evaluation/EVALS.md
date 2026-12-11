# Evals: model-evaluation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: evaluate honestly.”

**Pass when:**
- Test set untouched
- Baseline beaten
- Subgroups checked

## Scenario 2: repair
**Prompt:** “Here is the current state: Report only training accuracy. Improve it.”

**Pass when:**
- The result moves toward: Held-out evaluation
- Test set untouched
- Baseline beaten
- Subgroups checked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Hold out a test set you never tune on
- The agent says what it skipped and why
