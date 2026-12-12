# Evals: github-actions-ci

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: continuous integration that helps.”

**Pass when:**
- Run tests and lint on every pull request
- Cache dependencies
- Keep jobs fast and focused

## Scenario 2: repair
**Prompt:** “Here is the current state: A workflow that takes 40 minutes and is often ignored. Improve it.”

**Pass when:**
- The result moves toward: A 5-minute workflow that blocks failing merges
- Run tests and lint on every pull request
- Cache dependencies
- Keep jobs fast and focused

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run tests and lint on every pull request
- The agent says what it skipped and why
