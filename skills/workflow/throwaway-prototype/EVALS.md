# Evals: throwaway-prototype

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build a throwaway prototype to answer a design question (screen or logic) before building for real.”

**Pass when:**
- State the single question the prototype answers
- Build the cheapest thing that answers it
- Label it as disposable

## Scenario 2: repair
**Prompt:** “Here is the current state: Grow the prototype into the product. Improve it.”

**Pass when:**
- The result moves toward: Two-hour prototype, answer noted, code deleted
- State the single question the prototype answers
- Build the cheapest thing that answers it
- Label it as disposable

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: State the single question the prototype answers
- The agent says what it skipped and why
