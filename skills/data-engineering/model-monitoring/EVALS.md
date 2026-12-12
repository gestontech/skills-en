# Evals: model-monitoring

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: watch models after launch.”

**Pass when:**
- Track input drift and prediction quality
- Compare against the training baseline
- Alert on meaningful changes

## Scenario 2: repair
**Prompt:** “Here is the current state: Deploy the model and never look again. Improve it.”

**Pass when:**
- The result moves toward: A dashboard of accuracy and drift with alerts
- Track input drift and prediction quality
- Compare against the training baseline
- Alert on meaningful changes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Track input drift and prediction quality
- The agent says what it skipped and why
