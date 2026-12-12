# Evals: fortran-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common Fortran security traps.”

**Pass when:**
- Check array bounds in tests and validate input sizes
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: reading past the end of an array. Improve it.”

**Pass when:**
- The result moves toward: compiling tests with -fcheck=bounds
- Check array bounds in tests and validate input sizes
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check array bounds in tests and validate input sizes
- The agent says what it skipped and why
