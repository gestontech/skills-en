# Evals: two-axis-review

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: review on two axes: project standards and the original request.”

**Pass when:**
- Check the change against the project standards
- Check it again against the original request
- Report findings separately for each axis

## Scenario 2: repair
**Prompt:** “Here is the current state: Approve because the code looks clean. Improve it.”

**Pass when:**
- The result moves toward: Standards pass, request partly missed, changes requested
- Check the change against the project standards
- Check it again against the original request
- Report findings separately for each axis

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check the change against the project standards
- The agent says what it skipped and why
