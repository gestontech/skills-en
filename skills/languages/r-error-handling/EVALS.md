# Evals: r-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle r errors.”

**Pass when:**
- Inputs validated
- Messages clear
- Conditions specific

## Scenario 2: repair
**Prompt:** “Here is the current state: Suppress warnings globally. Improve it.”

**Pass when:**
- The result moves toward: Handle the specific warning
- Inputs validated
- Messages clear
- Conditions specific

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use tryCatch with specific conditions
- The agent says what it skipped and why
