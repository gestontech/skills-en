# Evals: matlab-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use matlab parallelism.”

**Pass when:**
- Iterations independent
- Data transfer small
- Pool configured

## Scenario 2: repair
**Prompt:** “Here is the current state: parfor with dependent iterations. Improve it.”

**Pass when:**
- The result moves toward: Restructure the loop
- Iterations independent
- Data transfer small
- Pool configured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use parfor for independent iterations
- The agent says what it skipped and why
