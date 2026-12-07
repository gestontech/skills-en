# Evals: elixir-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle elixir errors.”

**Pass when:**
- Tuples used
- Supervisors in place
- No blanket rescue

## Scenario 2: repair
**Prompt:** “Here is the current state: rescue _ -> nil. Improve it.”

**Pass when:**
- The result moves toward: Let the supervisor restart it
- Tuples used
- Supervisors in place
- No blanket rescue

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Return ok and error tuples for expected failures
- The agent says what it skipped and why
