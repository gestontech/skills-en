# Evals: mutation-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: check that tests can fail.”

**Pass when:**
- Run it on important logic, not everything
- Review surviving mutants
- Add tests that kill them

## Scenario 2: repair
**Prompt:** “Here is the current state: High coverage but tests that never fail. Improve it.”

**Pass when:**
- The result moves toward: Surviving mutant found a missing boundary test
- Run it on important logic, not everything
- Review surviving mutants
- Add tests that kill them

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run it on important logic, not everything
- The agent says what it skipped and why
