# Evals: test-data

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage test data.”

**Pass when:**
- Build data with small factories
- Keep tests independent
- Avoid real personal data

## Scenario 2: repair
**Prompt:** “Here is the current state: A shared database dump no one understands. Improve it.”

**Pass when:**
- The result moves toward: A factory that sets only what the test needs
- Build data with small factories
- Keep tests independent
- Avoid real personal data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Build data with small factories
- The agent says what it skipped and why
