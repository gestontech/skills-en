# Evals: pull-requests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: easy contributions.”

**Pass when:**
- Template present
- Delay respected
- Contributors thanked

## Scenario 2: repair
**Prompt:** “Here is the current state: A 3000-line pull request. Improve it.”

**Pass when:**
- The result moves toward: An 80-line pull request
- Template present
- Delay respected
- Contributors thanked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pull request template
- The agent says what it skipped and why
