# Evals: php-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage PHP dependencies.”

**Pass when:**
- Manage dependencies with Composer with composer.lock committed
- Commit the lock file or pinned versions
- Audit with composer audit in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Install whatever version is latest on the day. Improve it.”

**Pass when:**
- The result moves toward: Composer with composer.lock committed, checked by composer audit
- Manage dependencies with Composer with composer.lock committed
- Commit the lock file or pinned versions
- Audit with composer audit in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Manage dependencies with Composer with composer.lock committed
- The agent says what it skipped and why
