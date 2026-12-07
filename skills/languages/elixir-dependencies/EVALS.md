# Evals: elixir-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage hex dependencies.”

**Pass when:**
- Lock committed
- Audit clean
- Deps few

## Scenario 2: repair
**Prompt:** “Here is the current state: Unreviewed git dependencies. Improve it.”

**Pass when:**
- The result moves toward: Hex versions
- Lock committed
- Audit clean
- Deps few

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Commit mix.lock
- The agent says what it skipped and why
