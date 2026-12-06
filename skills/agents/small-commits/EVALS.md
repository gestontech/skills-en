# Evals: small-commits

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a clean history.”

**Pass when:**
- Readable history
- Easy rollback
- No useless file

## Scenario 2: repair
**Prompt:** “Here is the current state: “update”. Improve it.”

**Pass when:**
- The result moves toward: “Add search by color”
- Readable history
- Easy rollback
- No useless file

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One commit, one idea
- The agent says what it skipped and why
