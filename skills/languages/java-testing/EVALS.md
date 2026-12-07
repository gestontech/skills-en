# Evals: java-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test java with junit 5.”

**Pass when:**
- Real database tested
- Mocks limited
- Tests order-independent

## Scenario 2: repair
**Prompt:** “Here is the current state: Mock everything including the database. Improve it.”

**Pass when:**
- The result moves toward: Containerized database
- Real database tested
- Mocks limited
- Tests order-independent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use JUnit 5 and AssertJ
- The agent says what it skipped and why
