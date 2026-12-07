# Evals: zig-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle zig errors.”

**Pass when:**
- No ignored errors
- Cleanup on failure
- Errors named

## Scenario 2: repair
**Prompt:** “Here is the current state: catch unreachable on input. Improve it.”

**Pass when:**
- The result moves toward: Handle the error
- No ignored errors
- Cleanup on failure
- Errors named

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use error unions
- The agent says what it skipped and why
