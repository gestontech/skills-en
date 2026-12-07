# Evals: julia-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test julia code.”

**Pass when:**
- Tests exist
- Hot functions checked
- CI green

## Scenario 2: repair
**Prompt:** “Here is the current state: Run scripts and eyeball output. Improve it.”

**Pass when:**
- The result moves toward: @test
- Tests exist
- Hot functions checked
- CI green

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the Test standard library
- The agent says what it skipped and why
