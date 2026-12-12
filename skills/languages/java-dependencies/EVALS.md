# Evals: java-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage Java dependencies.”

**Pass when:**
- Manage dependencies with Maven or Gradle with version constraints
- Commit the lock file or pinned versions
- Audit with OWASP Dependency-Check in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Install whatever version is latest on the day. Improve it.”

**Pass when:**
- The result moves toward: Maven or Gradle with version constraints, checked by OWASP Dependency-Check
- Manage dependencies with Maven or Gradle with version constraints
- Commit the lock file or pinned versions
- Audit with OWASP Dependency-Check in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Manage dependencies with Maven or Gradle with version constraints
- The agent says what it skipped and why
