# Evals: microcopy

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: short interface text that guides.”

**Pass when:**
- Use verbs on buttons, such as Save changes
- Write errors that say what to do
- Keep the tone consistent

## Scenario 2: repair
**Prompt:** “Here is the current state: Submit, Error 500, Something went wrong. Improve it.”

**Pass when:**
- The result moves toward: Save changes, We could not save. Check your connection and retry.
- Use verbs on buttons, such as Save changes
- Write errors that say what to do
- Keep the tone consistent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use verbs on buttons, such as Save changes
- The agent says what it skipped and why
