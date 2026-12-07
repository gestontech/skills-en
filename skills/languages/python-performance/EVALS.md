# Evals: python-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up python sensibly.”

**Pass when:**
- Profile recorded
- Memory bounded
- Hot spot identified

## Scenario 2: repair
**Prompt:** “Here is the current state: Rewrite in C without measuring. Improve it.”

**Pass when:**
- The result moves toward: Profile and fix the hot loop
- Profile recorded
- Memory bounded
- Hot spot identified

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Profile with cProfile first
- The agent says what it skipped and why
