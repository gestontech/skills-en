# Evals: cobol-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle cobol errors.”

**Pass when:**
- Statuses checked
- Overflow handled
- Rejects logged

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignore file status. Improve it.”

**Pass when:**
- The result moves toward: Check after each operation
- Statuses checked
- Overflow handled
- Rejects logged

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check FILE STATUS after every file operation
- The agent says what it skipped and why
