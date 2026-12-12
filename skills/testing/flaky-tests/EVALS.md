# Evals: flaky-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: fix unreliable tests.”

**Pass when:**
- Quarantine a flaky test at once
- Find the cause: time, order, data or network
- Fix it or delete it

## Scenario 2: repair
**Prompt:** “Here is the current state: Re-run the build until it goes green. Improve it.”

**Pass when:**
- The result moves toward: Isolate the test, fix the shared state, restore it
- Quarantine a flaky test at once
- Find the cause: time, order, data or network
- Fix it or delete it

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Quarantine a flaky test at once
- The agent says what it skipped and why
