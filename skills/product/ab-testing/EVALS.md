# Evals: ab-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: run honest experiments.”

**Pass when:**
- Test one change against a clear metric
- Decide the sample size and duration in advance
- Do not stop at the first good result

## Scenario 2: repair
**Prompt:** “Here is the current state: Stop the test when the graph looks green. Improve it.”

**Pass when:**
- The result moves toward: Pre-set 14-day test with a fixed sample size
- Test one change against a clear metric
- Decide the sample size and duration in advance
- Do not stop at the first good result

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Test one change against a clear metric
- The agent says what it skipped and why
