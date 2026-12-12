# Evals: assembly-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage Assembly dependencies.”

**Pass when:**
- Manage dependencies with a documented list of external objects
- Commit the lock file or pinned versions
- Audit with a review of linked libraries in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Install whatever version is latest on the day. Improve it.”

**Pass when:**
- The result moves toward: A documented list of external objects, checked by a review of linked libraries
- Manage dependencies with a documented list of external objects
- Commit the lock file or pinned versions
- Audit with a review of linked libraries in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Manage dependencies with a documented list of external objects
- The agent says what it skipped and why
