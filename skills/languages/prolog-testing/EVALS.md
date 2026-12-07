# Evals: prolog-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test prolog code.”

**Pass when:**
- Failure cases tested
- CI green
- Modes tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Only query by hand. Improve it.”

**Pass when:**
- The result moves toward: plunit
- Failure cases tested
- CI green
- Modes tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use plunit
- The agent says what it skipped and why
