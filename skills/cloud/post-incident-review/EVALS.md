# Evals: post-incident-review

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: learn from failures.”

**Pass when:**
- Review within a week
- Actions have owners
- No blame

## Scenario 2: repair
**Prompt:** “Here is the current state: Find who to blame. Improve it.”

**Pass when:**
- The result moves toward: Find what failed in the system
- Review within a week
- Actions have owners
- No blame

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write a blameless review
- The agent says what it skipped and why
