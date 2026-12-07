# Evals: javascript-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a javascript project.”

**Pass when:**
- Install reproducible
- Node version pinned
- Scripts documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Different Node versions per developer. Improve it.”

**Pass when:**
- The result moves toward: A pinned Node version
- Install reproducible
- Node version pinned
- Scripts documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Commit the lock file
- The agent says what it skipped and why
