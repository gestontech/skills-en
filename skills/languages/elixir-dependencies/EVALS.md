# Evals: elixir-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage Elixir dependencies.”

**Pass when:**
- Manage dependencies with Mix with mix.lock committed
- Commit the lock file or pinned versions
- Audit with mix deps.audit in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Install whatever version is latest on the day. Improve it.”

**Pass when:**
- The result moves toward: Mix with mix.lock committed, checked by mix deps.audit
- Manage dependencies with Mix with mix.lock committed
- Commit the lock file or pinned versions
- Audit with mix deps.audit in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Manage dependencies with Mix with mix.lock committed
- The agent says what it skipped and why
