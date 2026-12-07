# Evals: bundle-size

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep javascript small.”

**Pass when:**
- Initial JS under 200 KB
- Budget enforced in CI
- Large libraries justified

## Scenario 2: repair
**Prompt:** “Here is the current state: Import a whole library for one function. Improve it.”

**Pass when:**
- The result moves toward: Import only that function
- Initial JS under 200 KB
- Budget enforced in CI
- Large libraries justified

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Set a size budget
- The agent says what it skipped and why
