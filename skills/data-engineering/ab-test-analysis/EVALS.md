# Evals: ab-test-analysis

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: analyze experiments correctly.”

**Pass when:**
- Fix the metric and sample size before the test
- Check that the groups are comparable
- Report the effect with its uncertainty

## Scenario 2: repair
**Prompt:** “Here is the current state: Peek daily and stop at the first win. Improve it.”

**Pass when:**
- The result moves toward: A pre-registered metric, a 14-day run and a confidence interval
- Fix the metric and sample size before the test
- Check that the groups are comparable
- Report the effect with its uncertainty

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Fix the metric and sample size before the test
- The agent says what it skipped and why
