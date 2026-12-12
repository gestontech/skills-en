# Evals: zig-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common Zig security traps.”

**Pass when:**
- Check bounds and use safe build modes while testing
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: ReleaseFast with unchecked indexing during tests. Improve it.”

**Pass when:**
- The result moves toward: Debug or ReleaseSafe in tests
- Check bounds and use safe build modes while testing
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check bounds and use safe build modes while testing
- The agent says what it skipped and why
