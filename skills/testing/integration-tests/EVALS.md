# Evals: integration-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test how parts work together.”

**Pass when:**
- Test real components together
- Use a real database in a container
- Reset the state between tests

## Scenario 2: repair
**Prompt:** “Here is the current state: Mock everything, so nothing real is tested. Improve it.”

**Pass when:**
- The result moves toward: API tested against a disposable database
- Test real components together
- Use a real database in a container
- Reset the state between tests

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Test real components together
- The agent says what it skipped and why
