# Evals: app-updates

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: updates without breakage.”

**Pass when:**
- Ship small updates often
- Support older data formats when you migrate
- Stage the rollout and watch crash rates

## Scenario 2: repair
**Prompt:** “Here is the current state: One huge yearly update that breaks saved data. Improve it.”

**Pass when:**
- The result moves toward: Staged 10 percent rollout with a migration test
- Ship small updates often
- Support older data formats when you migrate
- Stage the rollout and watch crash rates

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ship small updates often
- The agent says what it skipped and why
