# Evals: flaky-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: fix unreliable tests.”

**Pass when:**
- Flake rate measured
- Quarantine list is short
- No retry-until-green habit

## Scenario 2: repair
**Prompt:** “Here is the current state: Re-run until it passes. Improve it.”

**Pass when:**
- The result moves toward: Remove the shared state that causes it
- Flake rate measured
- Quarantine list is short
- No retry-until-green habit

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Quarantine a flaky test at once
- The agent says what it skipped and why
