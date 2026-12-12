# Evals: sql-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage SQL dependencies.”

**Pass when:**
- Manage dependencies with a migration tool and a pinned database version
- Commit the lock file or pinned versions
- Audit with extension and image version checks in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Install whatever version is latest on the day. Improve it.”

**Pass when:**
- The result moves toward: A migration tool and a pinned database version, checked by extension and image version checks
- Manage dependencies with a migration tool and a pinned database version
- Commit the lock file or pinned versions
- Audit with extension and image version checks in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Manage dependencies with a migration tool and a pinned database version
- The agent says what it skipped and why
