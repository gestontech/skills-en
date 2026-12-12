# Evals: pull-requests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: easy contributions.”

**Pass when:**
- Keep each pull request small
- Explain what and why in the description
- Link the issue

## Scenario 2: repair
**Prompt:** “Here is the current state: A 3000-line pull request with no description. Improve it.”

**Pass when:**
- The result moves toward: One change, a clear summary and a linked issue
- Keep each pull request small
- Explain what and why in the description
- Link the issue

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep each pull request small
- The agent says what it skipped and why
