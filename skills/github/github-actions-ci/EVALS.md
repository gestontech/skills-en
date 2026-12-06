# Evals: github-actions-ci

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: continuous integration that helps.”

**Pass when:**
- Badge shows status
- Runs under 10 minutes
- Failures readable

## Scenario 2: repair
**Prompt:** “Here is the current state: Tests only run on the maintainer’s laptop. Improve it.”

**Pass when:**
- The result moves toward: Automated checks on each push
- Badge shows status
- Runs under 10 minutes
- Failures readable

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run tests on every pull request
- The agent says what it skipped and why
