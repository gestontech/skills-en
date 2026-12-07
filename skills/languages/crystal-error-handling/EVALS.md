# Evals: crystal-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle crystal errors.”

**Pass when:**
- Nil handled
- Exceptions specific
- Context included

## Scenario 2: repair
**Prompt:** “Here is the current state: rescue Exception. Improve it.”

**Pass when:**
- The result moves toward: Rescue a specific class
- Nil handled
- Exceptions specific
- Context included

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Handle nil with the type system
- The agent says what it skipped and why
