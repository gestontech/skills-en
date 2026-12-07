# Evals: integration-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test how parts work together.”

**Pass when:**
- Tests fail when a boundary breaks
- Database reset between tests
- Suite under 5 minutes

## Scenario 2: repair
**Prompt:** “Here is the current state: Everything mocked so nothing real is tested. Improve it.”

**Pass when:**
- The result moves toward: A real test database in a container
- Tests fail when a boundary breaks
- Database reset between tests
- Suite under 5 minutes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Test real boundaries: database, queue, API
- The agent says what it skipped and why
