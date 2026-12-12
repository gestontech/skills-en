# Evals: deprecation-policy

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: retire components without chaos.”

**Pass when:**
- Announce deprecations early
- Give a timeline and a migration path
- Warn in code

## Scenario 2: repair
**Prompt:** “Here is the current state: Delete a component in a minor release. Improve it.”

**Pass when:**
- The result moves toward: Deprecated in v3 with a codemod, removed in v5
- Announce deprecations early
- Give a timeline and a migration path
- Warn in code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Announce deprecations early
- The agent says what it skipped and why
