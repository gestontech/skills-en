# Evals: lisp-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test common lisp code.”

**Pass when:**
- Suites run in CI
- Functions small
- Edge cases tested

## Scenario 2: repair
**Prompt:** “Here is the current state: REPL checks only. Improve it.”

**Pass when:**
- The result moves toward: Automated suites
- Suites run in CI
- Functions small
- Edge cases tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use FiveAM or Parachute
- The agent says what it skipped and why
