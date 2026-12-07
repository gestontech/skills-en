# Evals: crystal-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test crystal code.”

**Pass when:**
- Specs exist
- Behavior tested
- CI green

## Scenario 2: repair
**Prompt:** “Here is the current state: No specs. Improve it.”

**Pass when:**
- The result moves toward: Specs
- Specs exist
- Behavior tested
- CI green

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the built-in spec framework
- The agent says what it skipped and why
