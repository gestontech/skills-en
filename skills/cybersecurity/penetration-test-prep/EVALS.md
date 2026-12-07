# Evals: penetration-test-prep

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prepare for a security test.”

**Pass when:**
- Scope written
- Test environment ready
- Fix time reserved

## Scenario 2: repair
**Prompt:** “Here is the current state: Test production with no warning. Improve it.”

**Pass when:**
- The result moves toward: Scoped test on staging
- Scope written
- Test environment ready
- Fix time reserved

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define scope and rules
- The agent says what it skipped and why
