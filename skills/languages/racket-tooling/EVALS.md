# Evals: racket-tooling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep racket consistent.”

**Pass when:**
- Format enforced
- Deps declared
- Style consistent

## Scenario 2: repair
**Prompt:** “Here is the current state: Undeclared dependencies. Improve it.”

**Pass when:**
- The result moves toward: info.rkt deps
- Format enforced
- Deps declared
- Style consistent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use raco fmt
- The agent says what it skipped and why
