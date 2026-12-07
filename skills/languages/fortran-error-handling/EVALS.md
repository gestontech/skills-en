# Evals: fortran-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle fortran errors.”

**Pass when:**
- Allocations checked
- File errors handled
- Messages clear

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignore failed allocation. Improve it.”

**Pass when:**
- The result moves toward: Check stat
- Allocations checked
- File errors handled
- Messages clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check iostat and stat
- The agent says what it skipped and why
