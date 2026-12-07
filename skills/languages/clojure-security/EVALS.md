# Evals: clojure-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid clojure security traps.”

**Pass when:**
- edn used
- No eval on input
- Queries parameterized

## Scenario 2: repair
**Prompt:** “Here is the current state: read-string on user input. Improve it.”

**Pass when:**
- The result moves toward: clojure.edn/read-string
- edn used
- No eval on input
- Queries parameterized

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never read-string untrusted input
- The agent says what it skipped and why
