# Evals: kotlin-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep kotlin consistent.”

**Pass when:**
- Format enforced
- Detekt passes
- Style documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Style by habit. Improve it.”

**Pass when:**
- The result moves toward: Automated formatter
- Format enforced
- Detekt passes
- Style documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use ktlint or Spotless
- The agent says what it skipped and why
