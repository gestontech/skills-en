# Evals: common-lisp-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage Common Lisp dependencies.”

**Pass when:**
- Manage dependencies with Quicklisp or Qlot with a lock file
- Commit the lock file or pinned versions
- Audit with a review of library advisories in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Install whatever version is latest on the day. Improve it.”

**Pass when:**
- The result moves toward: Quicklisp or Qlot with a lock file, checked by a review of library advisories
- Manage dependencies with Quicklisp or Qlot with a lock file
- Commit the lock file or pinned versions
- Audit with a review of library advisories in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Manage dependencies with Quicklisp or Qlot with a lock file
- The agent says what it skipped and why
