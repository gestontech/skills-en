# Evals: lisp-tooling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep lisp consistent.”

**Pass when:**
- Warnings clean
- Style consistent
- Versions pinned

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignore compiler notes. Improve it.”

**Pass when:**
- The result moves toward: Fix warnings
- Warnings clean
- Style consistent
- Versions pinned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Follow community style
- The agent says what it skipped and why
