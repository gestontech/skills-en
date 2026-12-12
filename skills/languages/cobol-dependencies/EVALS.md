# Evals: cobol-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage COBOL dependencies.”

**Pass when:**
- Manage dependencies with a documented list of copybooks and libraries
- Commit the lock file or pinned versions
- Audit with vendor advisories and a review in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Install whatever version is latest on the day. Improve it.”

**Pass when:**
- The result moves toward: A documented list of copybooks and libraries, checked by vendor advisories and a review
- Manage dependencies with a documented list of copybooks and libraries
- Commit the lock file or pinned versions
- Audit with vendor advisories and a review in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Manage dependencies with a documented list of copybooks and libraries
- The agent says what it skipped and why
