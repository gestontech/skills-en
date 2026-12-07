# Evals: pascal-tooling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep pascal consistent.”

**Pass when:**
- Hints reviewed
- Format enforced
- Components pinned

## Scenario 2: repair
**Prompt:** “Here is the current state: Hints ignored. Improve it.”

**Pass when:**
- The result moves toward: Fix hints
- Hints reviewed
- Format enforced
- Components pinned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a formatter
- The agent says what it skipped and why
