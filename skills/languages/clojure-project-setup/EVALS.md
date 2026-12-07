# Evals: clojure-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a clojure project.”

**Pass when:**
- Versions pinned
- Namespaces clear
- REPL documented

## Scenario 2: repair
**Prompt:** “Here is the current state: One namespace with everything. Improve it.”

**Pass when:**
- The result moves toward: Focused namespaces
- Versions pinned
- Namespaces clear
- REPL documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use deps.edn or Leiningen
- The agent says what it skipped and why
