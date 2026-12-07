# Evals: branching-strategy

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: choose a branching model.”

**Pass when:**
- Branches live under a week
- Names descriptive
- Merged branches deleted

## Scenario 2: repair
**Prompt:** “Here is the current state: Branch that lives for months. Improve it.”

**Pass when:**
- The result moves toward: Small branch merged in two days
- Branches live under a week
- Names descriptive
- Merged branches deleted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Short-lived branches
- The agent says what it skipped and why
