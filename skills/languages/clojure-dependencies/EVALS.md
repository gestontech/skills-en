# Evals: clojure-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage clojure dependencies.”

**Pass when:**
- Versions pinned
- Outdated checked
- Tree small

## Scenario 2: repair
**Prompt:** “Here is the current state: Dependencies on a snapshot. Improve it.”

**Pass when:**
- The result moves toward: Released versions
- Versions pinned
- Outdated checked
- Tree small

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin versions in deps.edn
- The agent says what it skipped and why
