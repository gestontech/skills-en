# Evals: racket-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a racket project.”

**Pass when:**
- Package metadata complete
- Modules organized
- Versions pinned

## Scenario 2: repair
**Prompt:** “Here is the current state: Scripts without a package. Improve it.”

**Pass when:**
- The result moves toward: info.rkt
- Package metadata complete
- Modules organized
- Versions pinned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use raco pkg and info.rkt
- The agent says what it skipped and why
