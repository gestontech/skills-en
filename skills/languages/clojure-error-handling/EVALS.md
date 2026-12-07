# Evals: clojure-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle clojure errors.”

**Pass when:**
- Errors carry data
- Catches specific
- Context logged

## Scenario 2: repair
**Prompt:** “Here is the current state: Throw plain strings. Improve it.”

**Pass when:**
- The result moves toward: ex-info with a map
- Errors carry data
- Catches specific
- Context logged

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use ex-info with data maps
- The agent says what it skipped and why
