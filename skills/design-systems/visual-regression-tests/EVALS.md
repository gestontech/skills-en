# Evals: visual-regression-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: catch unintended visual changes.”

**Pass when:**
- Capture screenshots of components in each state
- Run them on every pull request
- Review differences explicitly

## Scenario 2: repair
**Prompt:** “Here is the current state: Find visual breakage from user reports. Improve it.”

**Pass when:**
- The result moves toward: Screenshot diffs reviewed before merging
- Capture screenshots of components in each state
- Run them on every pull request
- Review differences explicitly

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Capture screenshots of components in each state
- The agent says what it skipped and why
