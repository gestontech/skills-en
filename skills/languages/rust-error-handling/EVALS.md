# Evals: rust-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle rust errors.”

**Pass when:**
- No unwrap on user input
- Errors carry context
- Library errors typed

## Scenario 2: repair
**Prompt:** “Here is the current state: .unwrap() everywhere. Improve it.”

**Pass when:**
- The result moves toward: Propagate with ?
- No unwrap on user input
- Errors carry context
- Library errors typed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Return Result instead of panicking
- The agent says what it skipped and why
