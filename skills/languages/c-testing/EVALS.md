# Evals: c-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test c code.”

**Pass when:**
- Sanitizers clean
- Failure paths covered
- Logic testable without hardware

## Scenario 2: repair
**Prompt:** “Here is the current state: Test only the success path. Improve it.”

**Pass when:**
- The result moves toward: Test allocation failures too
- Sanitizers clean
- Failure paths covered
- Logic testable without hardware

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a small framework such as Unity or CMocka
- The agent says what it skipped and why
