# Evals: lisp-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a common lisp project.”

**Pass when:**
- System defined
- Packages explicit
- Dist pinned

## Scenario 2: repair
**Prompt:** “Here is the current state: Load files by hand. Improve it.”

**Pass when:**
- The result moves toward: ASDF system
- System defined
- Packages explicit
- Dist pinned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define an ASDF system
- The agent says what it skipped and why
