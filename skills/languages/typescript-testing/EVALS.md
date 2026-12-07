# Evals: typescript-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test types and behavior.”

**Pass when:**
- Public types tested
- No as any in tests
- Shapes checked

## Scenario 2: repair
**Prompt:** “Here is the current state: Cast mocks to any. Improve it.”

**Pass when:**
- The result moves toward: Typed test builders
- Public types tested
- No as any in tests
- Shapes checked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Test runtime behavior as usual
- The agent says what it skipped and why
