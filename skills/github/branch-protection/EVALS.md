# Evals: branch-protection

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect the main branch.”

**Pass when:**
- Require pull requests for the main branch
- Require passing checks and a review
- Block force pushes and deletion

## Scenario 2: repair
**Prompt:** “Here is the current state: Anyone can push straight to main. Improve it.”

**Pass when:**
- The result moves toward: Main requires a review and green CI
- Require pull requests for the main branch
- Require passing checks and a review
- Block force pushes and deletion

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Require pull requests for the main branch
- The agent says what it skipped and why
