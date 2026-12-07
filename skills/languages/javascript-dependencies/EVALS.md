# Evals: javascript-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: control javascript dependencies.”

**Pass when:**
- CI installs from the lock file
- Audit reviewed
- Dependency count tracked

## Scenario 2: repair
**Prompt:** “Here is the current state: Install a package to pad a string. Improve it.”

**Pass when:**
- The result moves toward: Write the one-line helper
- CI installs from the lock file
- Audit reviewed
- Dependency count tracked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use npm ci in CI
- The agent says what it skipped and why
