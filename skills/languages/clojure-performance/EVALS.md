# Evals: clojure-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up clojure.”

**Pass when:**
- Reflection warnings fixed
- Benchmarks exist
- Hot paths hinted

## Scenario 2: repair
**Prompt:** “Here is the current state: Reflection in a tight loop. Improve it.”

**Pass when:**
- The result moves toward: Type hints
- Reflection warnings fixed
- Benchmarks exist
- Hot paths hinted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Turn on reflection warnings
- The agent says what it skipped and why
