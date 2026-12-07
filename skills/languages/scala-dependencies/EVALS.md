# Evals: scala-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage scala dependencies.”

**Pass when:**
- Versions pinned
- Updates reviewed
- Scan clean

## Scenario 2: repair
**Prompt:** “Here is the current state: Mixed binary versions of one library. Improve it.”

**Pass when:**
- The result moves toward: Consistent binary version
- Versions pinned
- Updates reviewed
- Scan clean

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin library versions
- The agent says what it skipped and why
