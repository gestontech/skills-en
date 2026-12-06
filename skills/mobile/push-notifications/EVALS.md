# Evals: push-notifications

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: respectful notifications.”

**Pass when:**
- Permission explained
- Frequency limited
- Easy to turn off

## Scenario 2: repair
**Prompt:** “Here is the current state: Permission prompt at launch. Improve it.”

**Pass when:**
- The result moves toward: Prompt after the first success
- Permission explained
- Frequency limited
- Easy to turn off

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask permission at the right moment
- The agent says what it skipped and why
