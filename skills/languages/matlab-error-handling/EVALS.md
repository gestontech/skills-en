# Evals: matlab-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle matlab errors.”

**Pass when:**
- Identifiers defined
- Inputs validated
- Messages clear

## Scenario 2: repair
**Prompt:** “Here is the current state: try with an empty catch. Improve it.”

**Pass when:**
- The result moves toward: Catch a specific identifier
- Identifiers defined
- Inputs validated
- Messages clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Raise errors with identifiers
- The agent says what it skipped and why
