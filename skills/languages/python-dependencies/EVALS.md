# Evals: python-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage python dependencies.”

**Pass when:**
- Lock file present
- Audit clean
- Dev tools not shipped

## Scenario 2: repair
**Prompt:** “Here is the current state: Unpinned requirements installed live. Improve it.”

**Pass when:**
- The result moves toward: Locked and audited dependencies
- Lock file present
- Audit clean
- Dev tools not shipped

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Commit a lock file
- The agent says what it skipped and why
