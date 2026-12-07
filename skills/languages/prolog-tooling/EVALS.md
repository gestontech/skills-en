# Evals: prolog-tooling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep prolog consistent.”

**Pass when:**
- Style checks on
- Predicates short
- No unused predicates

## Scenario 2: repair
**Prompt:** “Here is the current state: Cuts everywhere. Improve it.”

**Pass when:**
- The result moves toward: Clear logic
- Style checks on
- Predicates short
- No unused predicates

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Enable style checks
- The agent says what it skipped and why
