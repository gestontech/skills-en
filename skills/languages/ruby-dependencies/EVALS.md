# Evals: ruby-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage gems.”

**Pass when:**
- Audit clean
- Constraints sensible
- Gems maintained

## Scenario 2: repair
**Prompt:** “Here is the current state: Unpinned gem versions. Improve it.”

**Pass when:**
- The result moves toward: Pessimistic constraints
- Audit clean
- Constraints sensible
- Gems maintained

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Audit with bundler-audit
- The agent says what it skipped and why
