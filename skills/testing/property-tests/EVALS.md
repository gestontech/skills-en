# Evals: property-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test with generated inputs.”

**Pass when:**
- Properties stated
- Failures reproducible
- Found cases saved

## Scenario 2: repair
**Prompt:** “Here is the current state: Three hand-picked examples. Improve it.”

**Pass when:**
- The result moves toward: A rule checked against 1,000 random inputs
- Properties stated
- Failures reproducible
- Found cases saved

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: State a rule that must always hold
- The agent says what it skipped and why
