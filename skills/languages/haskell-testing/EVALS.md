# Evals: haskell-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test haskell code.”

**Pass when:**
- Properties written
- Pure core tested
- CI green

## Scenario 2: repair
**Prompt:** “Here is the current state: Only example-based tests. Improve it.”

**Pass when:**
- The result moves toward: Property tests
- Properties written
- Pure core tested
- CI green

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Hspec or Tasty
- The agent says what it skipped and why
