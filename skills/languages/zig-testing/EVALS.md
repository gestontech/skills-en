# Evals: zig-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test zig code.”

**Pass when:**
- Leak detection on
- Error paths tested
- Tests in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Skip tests for allocation failures. Improve it.”

**Pass when:**
- The result moves toward: Testing allocator
- Leak detection on
- Error paths tested
- Tests in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write test blocks beside code
- The agent says what it skipped and why
