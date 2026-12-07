# Evals: lisp-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up common lisp.”

**Pass when:**
- Profile reviewed
- Declarations added
- Consing measured

## Scenario 2: repair
**Prompt:** “Here is the current state: Generic arithmetic in hot loops. Improve it.”

**Pass when:**
- The result moves toward: Type declarations
- Profile reviewed
- Declarations added
- Consing measured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Declare types in hot code
- The agent says what it skipped and why
