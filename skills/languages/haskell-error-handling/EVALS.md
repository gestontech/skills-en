# Evals: haskell-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle haskell errors.”

**Pass when:**
- No partial functions
- Errors typed
- Exceptions at the edge

## Scenario 2: repair
**Prompt:** “Here is the current state: fromJust on user input. Improve it.”

**Pass when:**
- The result moves toward: Pattern match both cases
- No partial functions
- Errors typed
- Exceptions at the edge

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Maybe and Either
- The agent says what it skipped and why
