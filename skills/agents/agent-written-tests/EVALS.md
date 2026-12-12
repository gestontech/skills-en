# Evals: agent-written-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: have agents write useful tests.”

**Pass when:**
- Ask for tests that check behavior, not implementation
- Include edge cases and failures
- Run the tests and show the result

## Scenario 2: repair
**Prompt:** “Here is the current state: Tests that assert the mock was called. Improve it.”

**Pass when:**
- The result moves toward: A test per rule, including the empty and error cases
- Ask for tests that check behavior, not implementation
- Include edge cases and failures
- Run the tests and show the result

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask for tests that check behavior, not implementation
- The agent says what it skipped and why
